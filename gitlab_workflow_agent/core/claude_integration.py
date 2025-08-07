"""Claude Code集成模块"""

import subprocess
from typing import Any

from rich.console import Console

console = Console()


class ClaudeCodeClient:
    """Claude Code客户端集成"""

    def __init__(self):
        self.claude_cmd = "claude"

    def is_authenticated(self) -> bool:
        """检查Claude Code是否已认证"""
        try:
            result = subprocess.run(
                [self.claude_cmd, "auth", "status"],
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            return result.returncode == 0 and "authenticated" in result.stdout.lower()
        except Exception as e:
            console.print(f"[red]检查Claude Code认证状态失败:[/red] {e!s}")
            return False

    def check_claude_availability(self) -> bool:
        """检查Claude Code命令是否可用"""
        try:
            result = subprocess.run(
                [self.claude_cmd, "--version"],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
            return result.returncode == 0
        except Exception:
            return False

    def generate_response(self, prompt: str, max_tokens: int = 2000) -> str | None:
        """使用Claude Code生成响应"""
        try:
            # 构建claude命令
            cmd = [self.claude_cmd, "--no-interactive", "--max-tokens", str(max_tokens)]

            # 执行命令
            result = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True,
                text=True,
                timeout=120,
                check=False,  # 2分钟超时
            )

            if result.returncode == 0:
                return result.stdout.strip()
            else:
                console.print(f"[red]Claude Code执行失败:[/red] {result.stderr}")
                return None

        except subprocess.TimeoutExpired:
            console.print("[red]Claude Code响应超时[/red]")
            return None
        except Exception as e:
            console.print(f"[red]调用Claude Code失败:[/red] {e!s}")
            return None

    def generate_issue_analysis(self, issue_data: dict[str, Any]) -> str | None:
        """生成issue分析"""
        prompt = f"""
请分析以下GitLab Issue，提供开发建议和实施计划：

**Issue信息：**
- 标题: {issue_data["title"]}
- 项目: {issue_data["project"]["path_with_namespace"]}
- 描述: {issue_data["description"]}
- 标签: {", ".join(issue_data["labels"]) if issue_data["labels"] else "无"}
- 状态: {issue_data["state"]}

**请提供：**
1. Issue需求分析
2. 技术实施建议
3. 开发步骤规划
4. 需要注意的风险点

请用中文回复，保持简洁明了。
"""

        return self.generate_response(prompt)

    def generate_development_plan(
        self, issue_data: dict[str, Any], repo_structure: str | None = None
    ) -> str | None:
        """生成开发计划"""
        repo_info = f"\n**代码库结构:**\n{repo_structure}" if repo_structure else ""

        prompt = f"""
基于以下GitLab Issue，生成详细的开发计划：

**Issue信息：**
- 标题: {issue_data["title"]}
- 项目: {issue_data["project"]["path_with_namespace"]}
- 描述: {issue_data["description"]}
- 标签: {", ".join(issue_data["labels"]) if issue_data["labels"] else "无"}
{repo_info}

**请生成详细的开发计划，包含：**
1. 需求分解和任务分工
2. 技术方案选择
3. 文件修改清单
4. 开发步骤顺序
5. 测试验证方案
6. 预估工作量

请用Markdown格式回复，中文表述。
"""

        return self.generate_response(prompt, max_tokens=4000)

    def get_auth_status(self) -> dict[str, Any]:
        """获取认证状态详情"""
        try:
            result = subprocess.run(
                [self.claude_cmd, "auth", "status"],
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )

            return {
                "is_authenticated": result.returncode == 0,
                "status_output": result.stdout,
                "error_output": result.stderr,
                "command_available": True,
            }
        except Exception as e:
            return {
                "is_authenticated": False,
                "status_output": "",
                "error_output": str(e),
                "command_available": False,
            }

    def login_prompt(self) -> bool:
        """提示用户登录Claude Code"""
        console.print("[yellow]Claude Code未认证，请先登录[/yellow]")
        console.print("运行以下命令登录：")
        console.print(f"[bold cyan]{self.claude_cmd} auth login[/bold cyan]")

        from rich.prompt import Confirm

        return Confirm.ask("登录完成后继续？")
