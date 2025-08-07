"""配置管理模块"""

import os
from pathlib import Path
from typing import Any

import yaml


class Config:
    """GitLab工作流代理配置管理类"""

    def __init__(self, config_path: str | None = None):
        self.config_path = Path(config_path) if config_path else self._get_default_config_path()
        self._config: dict[str, Any] = {}
        self.load()

    def _get_default_config_path(self) -> Path:
        """获取默认配置文件路径"""
        home = Path.home()
        config_dir = home / ".gitlab-workflow"
        config_dir.mkdir(exist_ok=True)
        return config_dir / "config.yaml"

    def load(self) -> None:
        """加载配置文件"""
        if self.config_path.exists():
            with self.config_path.open(encoding="utf-8") as f:
                self._config = yaml.safe_load(f) or {}
        else:
            self._config = self._get_default_config()
            self.save()

    def save(self) -> None:
        """保存配置到文件"""
        self.config_path.parent.mkdir(exist_ok=True)
        with self.config_path.open("w", encoding="utf-8") as f:
            yaml.dump(self._config, f, default_flow_style=False, allow_unicode=True)

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value

    def set(self, key: str, value: Any) -> None:
        """设置配置值"""
        keys = key.split(".")
        config = self._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save()

    @property
    def gitlab_url(self) -> str:
        return self.get("gitlab.url", "")

    @property
    def gitlab_token(self) -> str:
        # 优先使用配置文件中的token，然后是环境变量
        config_token = self.get("gitlab.token", "")
        if config_token:
            return config_token
        return os.getenv("GITLAB_TOKEN", "")

    @property
    def ai_provider(self) -> str:
        return self.get("ai.provider", "claude")

    @property
    def ai_api_key(self) -> str:
        provider = self.ai_provider
        if provider == "claude":
            return self.get("ai.api_key", os.getenv("ANTHROPIC_API_KEY", ""))
        elif provider == "gemini":
            return self.get("ai.api_key", os.getenv("GOOGLE_API_KEY", ""))
        return self.get("ai.api_key", "")

    @property
    def use_claude_code(self) -> bool:
        """是否使用Claude Code"""
        return self.get("ai.use_claude_code", True)

    @property
    def repositories_base_path(self) -> str:
        return self.get("repositories.base_path", "~/workspace")

    @property
    def auto_clone(self) -> bool:
        return self.get("repositories.auto_clone", True)

    @property
    def language(self) -> str:
        """获取界面语言"""
        return self.get("ui.language", "en")

    def _get_default_config(self) -> dict[str, Any]:
        """获取默认配置"""
        return {
            "gitlab": {"url": "https://gitlab.com", "token": ""},
            "ai": {
                "provider": "claude",
                "use_claude_code": True,  # 优先使用Claude Code
                "api_key": "",
            },
            "repositories": {
                "auto_clone": False,  # 默认不自动克隆
                "base_path": "~/workspace",
            },
            "ui": {
                "language": "en"  # 默认英文
            },
        }

    def is_configured(self) -> bool:
        """检查是否已配置必要信息"""
        gitlab_ok = bool(self.gitlab_url and self.gitlab_token)

        # 如果使用Claude Code，不需要API密钥
        if self.ai_provider == "claude" and self.use_claude_code:
            return gitlab_ok

        # 其他情况需要API密钥
        return gitlab_ok and bool(self.ai_api_key)

    def validate(self) -> tuple[bool, str]:
        """验证配置完整性"""
        if not self.gitlab_url:
            return False, "GitLab URL not configured"
        if not self.gitlab_token:
            return False, "GitLab Token not configured"

        # 检查AI配置
        if self.ai_provider == "claude" and self.use_claude_code:
            # 使用Claude Code时，检查是否已认证
            from ..core.claude_integration import ClaudeCodeClient

            claude_client = ClaudeCodeClient()
            if not claude_client.check_claude_availability():
                return False, "Claude Code command not available, please install Claude Code CLI"
            if not claude_client.is_authenticated():
                return False, "Claude Code not authenticated, please run 'claude auth login'"
        elif not self.ai_api_key:
            return False, f"{self.ai_provider} API Key not configured"

        return True, "Configuration validation passed"
