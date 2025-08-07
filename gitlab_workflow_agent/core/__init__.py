"""核心模块"""

from .claude_integration import ClaudeCodeClient
from .gitlab_client import GitLabClient

__all__ = ["ClaudeCodeClient", "GitLabClient"]
