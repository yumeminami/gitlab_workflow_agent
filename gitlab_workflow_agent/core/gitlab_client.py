"""GitLab客户端模块"""

from typing import Any

import gitlab
from rich.console import Console
from rich.table import Table

from ..utils.config import Config
from ..utils.i18n import _

console = Console()


class GitLabClient:
    """GitLab API客户端"""

    def __init__(self, config: Config):
        self.config = config
        self._gl: gitlab.Gitlab | None = None
        self._current_user: dict[str, Any] | None = None

    def connect(self) -> bool:
        """连接到GitLab"""
        try:
            self._gl = gitlab.Gitlab(self.config.gitlab_url, private_token=self.config.gitlab_token)
            self._gl.auth()
            self._current_user = self._gl.user
            console.print(f"[green]✓[/green] {_('gitlab_connected')}: {self.config.gitlab_url}")
            console.print(
                f"[blue]{_('current_user')}:[/blue] {self._current_user.name} (@{self._current_user.username})"  # type: ignore[union-attr]
            )
            return True
        except Exception as e:
            console.print(f"[red]✗[/red] {_('gitlab_connection_failed')}: {e!s}")
            return False

    @property
    def gitlab(self) -> gitlab.Gitlab:
        """获取GitLab实例"""
        if self._gl is None:
            raise RuntimeError("未连接到GitLab，请先调用connect()方法")
        return self._gl

    @property
    def current_user(self) -> dict[str, Any]:
        """获取当前用户信息"""
        if self._current_user is None:
            raise RuntimeError("未连接到GitLab，请先调用connect()方法")
        return self._current_user

    def get_assigned_issues(
        self,
        project_ids: list[int] | None = None,
        state: str = "opened",
        labels: list[str] | None = None,
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        """获取分配给当前用户的issues

        Args:
            project_ids: 项目ID列表，如果为None则搜索所有项目
            state: issue状态 ('opened', 'closed', 'all')
            labels: 标签过滤列表
            limit: 最大返回数量

        Returns:
            issues列表
        """
        try:
            issues = []

            if project_ids:
                # 搜索指定项目的issues
                for project_id in project_ids:
                    project = self.gitlab.projects.get(project_id)
                    project_issues = project.issues.list(
                        assignee_id=self.current_user.id,  # type: ignore[attr-defined]
                        state=state,
                        labels=labels,
                        all=False,
                        per_page=min(limit, 100),
                    )
                    if project_issues:
                        issues.extend(self._format_issues(project_issues, project))
            else:
                # 搜索所有分配给用户的issues
                # 使用scope=assigned_to_me参数，这是最有效的方式
                search_params = {
                    "scope": "assigned_to_me",
                    "state": state,
                    "all": False,
                    "per_page": min(limit, 100),
                }

                # 只在有labels时才添加labels参数
                if labels:
                    search_params["labels"] = labels

                all_issues = self.gitlab.issues.list(**search_params)

                if not all_issues:
                    return []

                # 获取项目信息
                project_cache = {}
                for issue in all_issues:
                    project_id = issue.project_id
                    if project_id not in project_cache:
                        try:
                            project_cache[project_id] = self.gitlab.projects.get(project_id)
                        except Exception:
                            project_cache[project_id] = None

                    project = project_cache[project_id]
                    issues.extend(self._format_issues([issue], project))

            return issues[:limit]

        except Exception as e:
            console.print(f"[red]{_('issues_fetch_failed')}:[/red] {e!s}")
            return []

    def get_authored_issues(
        self,
        project_ids: list[int] | None = None,
        state: str = "opened",
        labels: list[str] | None = None,
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        """获取当前用户创建的issues

        Args:
            project_ids: 项目ID列表，如果为None则搜索所有项目
            state: issue状态 ('opened', 'closed', 'all')
            labels: 标签过滤列表
            limit: 最大返回数量

        Returns:
            issues列表
        """
        try:
            issues = []

            if project_ids:
                # 搜索指定项目的issues
                for project_id in project_ids:
                    project = self.gitlab.projects.get(project_id)
                    search_params = {
                        "author_id": self.current_user.id,  # type: ignore[attr-defined]
                        "state": state,
                        "all": False,
                        "per_page": min(limit, 100),
                    }
                    if labels:
                        search_params["labels"] = labels

                    project_issues = project.issues.list(**search_params)
                    if project_issues:
                        issues.extend(self._format_issues(project_issues, project))
            else:
                # 搜索所有用户创建的issues
                search_params = {
                    "author_id": self.current_user.id,  # type: ignore[attr-defined]
                    "state": state,
                    "all": False,
                    "per_page": min(limit, 100),
                }

                if labels:
                    search_params["labels"] = labels

                all_issues = self.gitlab.issues.list(**search_params)

                if all_issues:
                    issues = self._format_issues_with_projects(all_issues)

            return issues[:limit]

        except Exception as e:
            console.print(f"[red]{_('issues_fetch_failed')}:[/red] {e!s}")
            return []

    def _format_issues(self, issues: list[Any], project: Any | None) -> list[dict[str, Any]]:
        """格式化issues数据"""
        formatted_issues: list[dict[str, Any]] = []

        if not issues:
            return formatted_issues

        for issue in issues:
            try:
                formatted_issue = {
                    "id": getattr(issue, "iid", 0),
                    "project_id": getattr(issue, "project_id", 0),
                    "title": getattr(issue, "title", ""),
                    "description": getattr(issue, "description", "") or "",
                    "state": getattr(issue, "state", ""),
                    "labels": getattr(issue, "labels", None) or [],
                    "web_url": getattr(issue, "web_url", ""),
                    "created_at": getattr(issue, "created_at", ""),
                    "updated_at": getattr(issue, "updated_at", ""),
                    "author": self._format_user(getattr(issue, "author", None)),
                    "assignee": self._format_user(getattr(issue, "assignee", None)),
                    "project": {
                        "name": getattr(project, "name", "Unknown") if project else "Unknown",
                        "path_with_namespace": getattr(
                            project, "path_with_namespace", "unknown/project"
                        )
                        if project
                        else "unknown/project",
                        "web_url": getattr(project, "web_url", "") if project else "",
                    },
                }
                formatted_issues.append(formatted_issue)
            except Exception as e:
                console.print(f"[yellow]{_('skip_format_issue')}: {e!s}[/yellow]")
                continue

        return formatted_issues

    def _format_user(self, user: Any) -> dict[str, str] | None:
        """格式化用户信息"""
        if not user:
            return None

        try:
            if isinstance(user, dict):
                return {"name": user.get("name", ""), "username": user.get("username", "")}
            else:
                return {
                    "name": getattr(user, "name", ""),
                    "username": getattr(user, "username", ""),
                }
        except Exception:
            return {"name": "", "username": ""}

    def _format_issues_with_projects(self, issues: list[Any]) -> list[dict[str, Any]]:
        """格式化issues并获取项目信息"""
        formatted_issues = []
        project_cache = {}

        for issue in issues:
            try:
                project_id = getattr(issue, "project_id", 0)
                if project_id not in project_cache:
                    try:
                        project_cache[project_id] = self.gitlab.projects.get(project_id)
                    except Exception:
                        project_cache[project_id] = None

                project = project_cache[project_id]
                formatted_issues.extend(self._format_issues([issue], project))
            except Exception as e:
                console.print(f"[yellow]{_('skip_format_issue')}: {e!s}[/yellow]")
                continue

        return formatted_issues

    def get_projects(self, owned: bool = False, membership: bool = True) -> list[dict[str, Any]]:
        """获取用户相关的项目列表

        Args:
            owned: 是否只获取拥有的项目
            membership: 是否获取成员项目

        Returns:
            项目列表
        """
        try:
            projects = self.gitlab.projects.list(
                owned=owned, membership=membership, all=False, per_page=100
            )

            formatted_projects = []
            for project in projects:
                try:
                    formatted_projects.append(
                        {
                            "id": getattr(project, "id", 0),
                            "name": getattr(project, "name", ""),
                            "path_with_namespace": getattr(project, "path_with_namespace", ""),
                            "description": getattr(project, "description", "") or "",
                            "web_url": getattr(project, "web_url", ""),
                            "ssh_url_to_repo": getattr(project, "ssh_url_to_repo", ""),
                            "http_url_to_repo": getattr(project, "http_url_to_repo", ""),
                            "default_branch": getattr(project, "default_branch", "main"),
                        }
                    )
                except Exception as e:
                    console.print(f"[yellow]{_('skip_format_project')}: {e!s}[/yellow]")
                    continue

            return formatted_projects

        except Exception as e:
            console.print(f"[red]{_('projects_fetch_failed')}:[/red] {e!s}")
            return []

    def display_issues_table(self, issues: list[dict[str, Any]]) -> None:
        """以表格形式显示issues"""
        if not issues:
            console.print(f"[yellow]{_('no_assigned_issues_found')}[/yellow]")
            return

        table = Table(title=f"{_('assigned_issues_title')} ({len(issues)})")

        table.add_column(_("table_id"), style="cyan", no_wrap=True)
        table.add_column(_("table_project"), style="magenta")
        table.add_column(_("table_title"), style="white", max_width=50)
        table.add_column(_("table_state"), style="green")
        table.add_column(_("table_labels"), style="blue")
        table.add_column(_("table_created"), style="dim")

        for issue in issues:
            labels_str = ", ".join(issue["labels"]) if issue["labels"] else "-"
            created_at = issue["created_at"][:10] if issue["created_at"] else "-"

            table.add_row(
                str(issue["id"]),
                issue["project"]["path_with_namespace"],
                issue["title"],
                issue["state"],
                labels_str,
                created_at,
            )

        console.print(table)

        # 显示详细信息提示
        console.print(f"\n[dim]💡 {_('show_issue_details_hint')}[/dim]")
