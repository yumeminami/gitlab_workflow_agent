"""Main CLI module"""

import os

import click
from rich.console import Console
from rich.prompt import Confirm, Prompt

from ..core.gitlab_client import GitLabClient
from ..utils.config import Config
from ..utils.i18n import _, get_i18n

console = Console()


def init_i18n():
    """Initialize internationalization settings"""
    try:
        config = Config()
        get_i18n().set_language(config.language)
    except Exception:
        # If config loading fails, use default English
        get_i18n().set_language("en")


@click.group()
@click.version_option()
def main():
    """GitLab Workflow Agent - AI-powered GitLab workflow automation tool"""
    init_i18n()
    pass


@main.command()
@click.option("--lang", help="Set language (en/zh)")
def config(lang: str | None):
    """Configure GitLab Workflow Agent"""

    # If language is specified, set it first
    if lang:
        if lang in ["en", "zh"]:
            config_obj = Config()
            config_obj.set("ui.language", lang)
            get_i18n().set_language(lang)
            console.print(f"{_('language_set_to', lang=lang)}")
            return
        else:
            console.print("Supported languages: en, zh")
            return

    console.print(f"[bold blue]{_('gitlab_workflow_config')}[/bold blue]")

    config = Config()

    # Show current configuration status
    if config.config_path.exists():
        console.print(f"\n[cyan]{_('current_config')}:[/cyan]")

        # GitLab configuration status
        current_gitlab_url = config.gitlab_url
        current_gitlab_token = config.gitlab_token

        console.print(f"  {_('gitlab_url')}: {current_gitlab_url or '[Not configured]'}")

        if current_gitlab_token:
            if config.get("gitlab.token"):
                console.print(f"  {_('gitlab_token_configured_file')}")
            else:
                console.print(f"  {_('gitlab_token_configured_env')}")
        else:
            console.print(f"  {_('gitlab_token_not_configured')}")

        console.print(f"  {_('ai_provider')}: {config.ai_provider}")
        if config.ai_provider == "claude" and config.use_claude_code:
            console.print(f"  {_('ai_auth_claude_code')}")
        elif config.ai_api_key:
            console.print(f"  {_('ai_auth_api_key')}")
        else:
            console.print(f"  {_('ai_auth_not_configured')}")

        auto_clone_text = _("auto_clone_enabled") if config.auto_clone else _("auto_clone_disabled")
        console.print(f"  {auto_clone_text}")
        if config.auto_clone:
            console.print(f"  {_('repository_base_path')}: {config.repositories_base_path}")

        # Ask whether to modify
        if not Confirm.ask(f"\n{_('modify_config_prompt')}", default=False):
            console.print(_("config_unchanged"))
            return

    # GitLab配置
    console.print(f"\n[yellow]{_('configure_gitlab_connection')}[/yellow]")

    # GitLab URL
    current_url = config.gitlab_url or "https://gitlab.com"
    gitlab_url = Prompt.ask("GitLab URL", default=current_url)

    # GitLab Token配置
    env_token = os.getenv("GITLAB_TOKEN", "")
    current_config_token = config.get("gitlab.token", "")
    current_token = config.gitlab_token

    if env_token and current_config_token:
        console.print(f"[dim]{_('env_and_config_token_detected')}[/dim]")
        token_source = Prompt.ask(
            _("token_source_choice"), choices=["env", "config", "new"], default="config"
        )
        if token_source == "env":
            gitlab_token = ""  # Clear config token, use env var
        elif token_source == "config":
            gitlab_token = current_config_token
        else:
            gitlab_token = Prompt.ask(_("enter_new_token"), password=True)
    elif env_token:
        console.print(f"[dim]{_('env_token_detected')}[/dim]")
        use_env = Confirm.ask(_("use_env_token"), default=True)
        gitlab_token = "" if use_env else Prompt.ask(_("gitlab_access_token"), password=True)
    else:
        gitlab_token = Prompt.ask(_("gitlab_access_token"), default=current_token, password=True)

    # AI配置
    console.print(f"\n[yellow]{_('configure_ai_provider')}[/yellow]")
    ai_provider = Prompt.ask(
        _("ai_provider"), choices=["claude", "gemini"], default=config.ai_provider
    )

    use_claude_code = False
    ai_api_key = ""

    if ai_provider == "claude":
        # Check if Claude Code is available
        from ..core.claude_integration import ClaudeCodeClient

        claude_client = ClaudeCodeClient()

        if claude_client.check_claude_availability():
            use_claude_code = Confirm.ask(_("use_claude_code_auth"), default=config.use_claude_code)

            if use_claude_code:
                # Check authentication status
                auth_status = claude_client.get_auth_status()
                if auth_status["is_authenticated"]:
                    console.print(f"[green]✓[/green] {_('claude_code_authenticated')}")
                else:
                    console.print(f"[yellow]{_('claude_code_not_authenticated')}[/yellow]")
                    if Confirm.ask(_("login_claude_code_now")):
                        console.print(f"[bold cyan]{_('run_login_command')}[/bold cyan]")
                        Prompt.ask(_("continue_after_login"))
            else:
                api_key_prompt = _("anthropic_api_key")
                ai_api_key = Prompt.ask(api_key_prompt, default=config.ai_api_key, password=True)
        else:
            console.print(f"[yellow]{_('claude_code_not_installed')}[/yellow]")
            api_key_prompt = _("anthropic_api_key")
            ai_api_key = Prompt.ask(api_key_prompt, default=config.ai_api_key, password=True)
    else:
        # Gemini uses API key
        api_key_prompt = _("google_api_key")
        ai_api_key = Prompt.ask(api_key_prompt, default=config.ai_api_key, password=True)

    # 仓库配置
    console.print(f"\n[yellow]{_('configure_repository_management')}[/yellow]")

    # Ask if auto clone
    auto_clone = Confirm.ask(_("auto_clone_for_issues"), default=config.auto_clone)

    base_path = config.repositories_base_path
    if auto_clone:
        # Only ask for path if auto clone is enabled
        base_path = Prompt.ask(_("repository_base_path"), default=config.repositories_base_path)

    # 保存配置
    config.set("gitlab.url", gitlab_url)
    config.set("gitlab.token", gitlab_token)
    config.set("ai.provider", ai_provider)
    config.set("ai.use_claude_code", use_claude_code)
    config.set("ai.api_key", ai_api_key)
    config.set("repositories.base_path", base_path)
    config.set("repositories.auto_clone", auto_clone)

    console.print(f"\n[green]✓[/green] {_('configuration_saved_to')}: {config.config_path}")

    # Validate configuration
    is_valid, message = config.validate()
    if is_valid:
        console.print(f"[green]✓[/green] {message}")

        # 测试GitLab连接
        if Confirm.ask(_("test_gitlab_connection"), default=True):
            client = GitLabClient(config)
            if client.connect():
                console.print(f"[green]✓[/green] {_('gitlab_connection_test_success')}")
            else:
                console.print(f"[red]✗[/red] {_('gitlab_connection_test_failed')}")
    else:
        console.print(f"[red]✗[/red] {message}")


@main.command(name="list-issues")
@click.option(
    "--state",
    default="opened",
    help="Issue state (opened/closed/all)",
    type=click.Choice(["opened", "closed", "all"]),
)
@click.option("--labels", help="Label filter (comma-separated)")
@click.option("--limit", default=20, help="Maximum display count")
@click.option(
    "--project-id", type=int, multiple=True, help="Specify project ID (can be used multiple times)"
)
@click.option("--author", is_flag=True, help="Show issues you created instead of assigned to you")
def list_issues(state: str, labels: str | None, limit: int, project_id: tuple, author: bool):
    """List assigned issues"""
    config = Config()

    # 验证配置
    is_valid, message = config.validate()
    if not is_valid:
        console.print(f"[red]✗[/red] {_('config_error')}: {message}")
        console.print(_("please_run_config"))
        return

    # 连接GitLab
    client = GitLabClient(config)
    if not client.connect():
        return

    # 处理标签过滤
    labels_list = None
    if labels:
        labels_list = [label.strip() for label in labels.split(",")]

    # 处理项目ID
    project_ids = list(project_id) if project_id else None

    # 获取issues
    if author:
        console.print(f"[blue]{_('fetching_authored_issues')}[/blue]")
        issues = client.get_authored_issues(
            project_ids=project_ids, state=state, labels=labels_list, limit=limit
        )
    else:
        console.print(f"[blue]{_('fetching_assigned_issues')}[/blue]")
        issues = client.get_assigned_issues(
            project_ids=project_ids, state=state, labels=labels_list, limit=limit
        )

    # 显示结果
    client.display_issues_table(issues)


@main.command(name="show-issue")
@click.option("--issue-id", required=True, type=int, help="Issue ID")
@click.option(
    "--project-id", type=int, help="Project ID (if there are multiple issues with the same ID)"
)
def show_issue(issue_id: int, project_id: int | None):
    """Show issue details"""
    config = Config()

    # 验证配置
    is_valid, message = config.validate()
    if not is_valid:
        console.print(f"[red]✗[/red] {_('config_error')}: {message}")
        return

    # 连接GitLab
    client = GitLabClient(config)
    if not client.connect():
        return

    try:
        # 如果指定了项目ID，直接从该项目获取issue
        if project_id:
            project = client.gitlab.projects.get(project_id)
            issue = project.issues.get(issue_id)
        else:
            # 从所有相关的issues中查找（包括分配给用户的和用户创建的）
            assigned_issues = client.get_assigned_issues(limit=1000)
            authored_issues = client.get_authored_issues(limit=1000)

            # 合并并去重
            all_issues = assigned_issues + authored_issues
            seen_ids = set()
            unique_issues = []
            for issue in all_issues:
                key = (issue["id"], issue["project_id"])
                if key not in seen_ids:
                    seen_ids.add(key)
                    unique_issues.append(issue)

            matching_issues = [i for i in unique_issues if i["id"] == issue_id]

            if not matching_issues:
                console.print(f"[red]{_('issue_not_found', id=issue_id)}[/red]")
                return
            elif len(matching_issues) > 1:
                console.print(f"[yellow]{_('multiple_issues_found', id=issue_id)}[/yellow]")
                for issue_data in matching_issues:
                    console.print(
                        f"  - {_('issue_project')}: {issue_data['project']['path_with_namespace']} (ID: {issue_data['project_id']})"
                    )
                return

            issue_data = matching_issues[0]
            project = client.gitlab.projects.get(issue_data["project_id"])
            issue = project.issues.get(issue_id)

        # 显示详细信息
        console.print(f"[bold blue]Issue #{issue.iid}[/bold blue]")
        console.print(f"[bold]{_('issue_title')}:[/bold] {issue.title}")
        console.print(f"[bold]{_('issue_project')}:[/bold] {project.path_with_namespace}")
        console.print(f"[bold]{_('issue_state')}:[/bold] {issue.state}")
        console.print(
            f"[bold]{_('issue_author')}:[/bold] {issue.author['name']} (@{issue.author['username']})"
        )
        if issue.assignee:
            console.print(
                f"[bold]{_('issue_assignee')}:[/bold] {issue.assignee['name']} (@{issue.assignee['username']})"
            )
        labels_text = ", ".join(issue.labels) if issue.labels else _("no_labels")
        console.print(f"[bold]{_('issue_labels')}:[/bold] {labels_text}")
        console.print(f"[bold]{_('issue_created_at')}:[/bold] {issue.created_at}")
        console.print(f"[bold]{_('issue_updated_at')}:[/bold] {issue.updated_at}")
        console.print(f"[bold]{_('issue_link')}:[/bold] {issue.web_url}")

        if issue.description:
            console.print(f"\n[bold]{_('issue_description')}:[/bold]")
            console.print(issue.description)

    except Exception as e:
        console.print(f"[red]{_('issue_details_fetch_failed')}:[/red] {e!s}")


@main.command(name="list-projects")
@click.option("--owned", is_flag=True, help="Show only owned projects")
def list_projects(owned: bool):
    """List related projects"""
    config = Config()

    # 验证配置
    is_valid, message = config.validate()
    if not is_valid:
        console.print(f"[red]✗[/red] {_('config_error')}: {message}")
        return

    # 连接GitLab
    client = GitLabClient(config)
    if not client.connect():
        return

    # 获取项目列表
    console.print(f"[blue]{_('fetching_projects')}[/blue]")
    projects = client.get_projects(owned=owned, membership=not owned)

    if not projects:
        console.print(f"[yellow]{_('no_projects_found')}[/yellow]")
        return

    # 显示项目列表
    from rich.table import Table

    table = Table(title=f"{_('projects_title')} ({len(projects)})")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column(_("table_name"), style="magenta")
    table.add_column(_("table_path"), style="blue")
    table.add_column(_("table_description"), style="white", max_width=50)

    for project in projects:
        description = (
            project["description"][:47] + "..."
            if len(project["description"]) > 50
            else project["description"]
        )
        table.add_row(
            str(project["id"]), project["name"], project["path_with_namespace"], description or "-"
        )

    console.print(table)


@main.command(name="analyze-issue")
@click.option("--issue-id", required=True, type=int, help="Issue ID")
@click.option("--project-id", type=int, help="Project ID")
def analyze_issue(issue_id: int, project_id: int | None):
    """Analyze issue with Claude and generate development suggestions"""
    config = Config()

    # 验证配置
    is_valid, message = config.validate()
    if not is_valid:
        console.print(f"[red]✗[/red] {_('config_error')}: {message}")
        return

    # 连接GitLab
    client = GitLabClient(config)
    if not client.connect():
        return

    try:
        # 获取issue信息
        if project_id:
            project = client.gitlab.projects.get(project_id)
            issue = project.issues.get(issue_id)
        else:
            # 从所有相关的issues中查找
            assigned_issues = client.get_assigned_issues(limit=1000)
            authored_issues = client.get_authored_issues(limit=1000)

            all_issues = assigned_issues + authored_issues
            seen_ids = set()
            unique_issues = []
            for issue in all_issues:
                key = (issue["id"], issue["project_id"])
                if key not in seen_ids:
                    seen_ids.add(key)
                    unique_issues.append(issue)

            matching_issues = [i for i in unique_issues if i["id"] == issue_id]

            if not matching_issues:
                console.print(f"[red]{_('issue_not_found', id=issue_id)}[/red]")
                return
            elif len(matching_issues) > 1:
                console.print(f"[yellow]{_('multiple_issues_found', id=issue_id)}[/yellow]")
                return

            issue_data = matching_issues[0]
            project = client.gitlab.projects.get(issue_data["project_id"])
            issue = project.issues.get(issue_id)

        # Format issue data
        issue_data = client._format_issues([issue], project)[0]

        console.print(f"[blue]{_('analyzing_issue', id=issue_id)}[/blue]")

        # 使用Claude Code或API分析issue
        if config.ai_provider == "claude" and config.use_claude_code:
            from ..core.claude_integration import ClaudeCodeClient

            claude_client = ClaudeCodeClient()

            if not claude_client.is_authenticated():
                console.print(f"[red]{_('claude_code_not_authenticated_hint')}[/red]")
                return

            analysis = claude_client.generate_issue_analysis(issue_data)
            if analysis:
                console.print(f"\n[bold green]{_('issue_analysis_result')}[/bold green]")
                console.print(analysis)
            else:
                console.print(f"[red]{_('analysis_failed')}[/red]")
        else:
            console.print(f"[yellow]{_('api_key_mode_not_implemented')}[/yellow]")
            console.print(f"[dim]{_('switch_to_claude_code_hint')}[/dim]")

    except Exception as e:
        console.print(f"[red]{_('issue_analysis_failed')}:[/red] {e!s}")


@main.command(name="generate-plan")
@click.option("--issue-id", required=True, type=int, help="Issue ID")
@click.option("--project-id", type=int, help="Project ID")
def generate_plan(issue_id: int, project_id: int | None):
    """Generate detailed development plan for issue"""
    config = Config()

    # 验证配置
    is_valid, message = config.validate()
    if not is_valid:
        console.print(f"[red]✗[/red] {_('config_error')}: {message}")
        return

    # 连接GitLab
    client = GitLabClient(config)
    if not client.connect():
        return

    try:
        # 获取issue信息
        if project_id:
            project = client.gitlab.projects.get(project_id)
            issue = project.issues.get(issue_id)
        else:
            # 从所有相关的issues中查找
            assigned_issues = client.get_assigned_issues(limit=1000)
            authored_issues = client.get_authored_issues(limit=1000)

            all_issues = assigned_issues + authored_issues
            seen_ids = set()
            unique_issues = []
            for issue in all_issues:
                key = (issue["id"], issue["project_id"])
                if key not in seen_ids:
                    seen_ids.add(key)
                    unique_issues.append(issue)

            matching_issues = [i for i in unique_issues if i["id"] == issue_id]

            if not matching_issues:
                console.print(f"[red]{_('issue_not_found', id=issue_id)}[/red]")
                return
            elif len(matching_issues) > 1:
                console.print(f"[yellow]{_('multiple_issues_found', id=issue_id)}[/yellow]")
                return

            issue_data = matching_issues[0]
            project = client.gitlab.projects.get(issue_data["project_id"])
            issue = project.issues.get(issue_id)

        # Format issue data
        issue_data = client._format_issues([issue], project)[0]

        console.print(f"[blue]{_('generating_plan', id=issue_id)}[/blue]")

        # 使用Claude Code生成开发计划
        if config.ai_provider == "claude" and config.use_claude_code:
            from ..core.claude_integration import ClaudeCodeClient

            claude_client = ClaudeCodeClient()

            if not claude_client.is_authenticated():
                console.print(f"[red]{_('claude_code_not_authenticated_hint')}[/red]")
                return

            plan = claude_client.generate_development_plan(issue_data)
            if plan:
                console.print(f"\n[bold green]{_('development_plan')}[/bold green]")
                console.print(plan)

                # Prompt to save plan
                if Confirm.ask(f"\n{_('save_plan_to_file')}"):
                    from pathlib import Path

                    filename = f"issue_{issue_id}_plan.md"
                    filepath = Path.cwd() / filename

                    with filepath.open("w", encoding="utf-8") as f:
                        f.write(f"{_('issue_plan_header', id=issue_id)}\n\n")
                        f.write(
                            f"{_('project_prefix')}{issue_data['project']['path_with_namespace']}\n"
                        )
                        f.write(f"{_('title_prefix')}{issue_data['title']}\n\n")
                        f.write(plan)

                    console.print(f"[green]✓[/green] {_('plan_saved_to')}: {filepath}")
            else:
                console.print(f"[red]{_('plan_generation_failed')}[/red]")
        else:
            console.print(f"[yellow]{_('api_key_mode_not_implemented')}[/yellow]")
            console.print(f"[dim]{_('switch_to_claude_code_hint')}[/dim]")

    except Exception as e:
        console.print(f"[red]{_('plan_generation_error')}:[/red] {e!s}")


if __name__ == "__main__":
    main()
