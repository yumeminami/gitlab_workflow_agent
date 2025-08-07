"""国际化支持模块"""

# 消息映射表
MESSAGES = {
    "en": {
        # 通用消息
        "success": "Success",
        "error": "Error",
        "warning": "Warning",
        "info": "Info",
        "config_saved": "Configuration saved to",
        "config_validation_passed": "Configuration validation passed",
        "config_validation_failed": "Configuration validation failed",
        # GitLab连接
        "gitlab_connected": "Successfully connected to GitLab",
        "gitlab_connection_failed": "Failed to connect to GitLab",
        "current_user": "Current user",
        # Issues相关
        "fetching_assigned_issues": "Fetching assigned issues...",
        "fetching_authored_issues": "Fetching authored issues...",
        "no_assigned_issues_found": "No assigned issues found",
        "no_authored_issues_found": "No authored issues found",
        "assigned_issues_title": "Assigned Issues",
        "authored_issues_title": "Authored Issues",
        "issue_not_found": "Issue with ID {id} not found",
        "multiple_issues_found": "Found multiple issues with ID {id}, please specify project ID:",
        "show_issue_details_hint": "Use 'gitlab-workflow show-issue --issue-id <ID>' to view details",
        # Issue详情
        "issue_title": "Title",
        "issue_project": "Project",
        "issue_state": "State",
        "issue_author": "Author",
        "issue_assignee": "Assignee",
        "issue_labels": "Labels",
        "issue_created_at": "Created",
        "issue_updated_at": "Updated",
        "issue_link": "Link",
        "issue_description": "Description",
        "no_labels": "None",
        # 表格列标题
        "table_id": "ID",
        "table_project": "Project",
        "table_title": "Title",
        "table_state": "State",
        "table_labels": "Labels",
        "table_created": "Created",
        "table_name": "Name",
        "table_path": "Path",
        "table_description": "Description",
        # 项目相关
        "fetching_projects": "Fetching project list...",
        "no_projects_found": "No projects found",
        "projects_title": "Projects",
        # 配置相关
        "gitlab_workflow_config": "GitLab Workflow Agent Configuration",
        "current_config": "Current Configuration",
        "gitlab_url": "GitLab URL",
        "gitlab_token_configured_file": "GitLab Token: Configured (from config file)",
        "gitlab_token_configured_env": "GitLab Token: Configured (from environment variable)",
        "gitlab_token_not_configured": "GitLab Token: Not configured",
        "ai_provider": "AI Provider",
        "ai_auth_claude_code": "AI Auth: Using Claude Code",
        "ai_auth_api_key": "AI Auth: API Key configured",
        "ai_auth_not_configured": "AI Auth: Not configured",
        "auto_clone_enabled": "Auto clone repositories: Yes",
        "auto_clone_disabled": "Auto clone repositories: No",
        "repository_base_path": "Repository base path",
        "modify_config_prompt": "Modify configuration?",
        "config_unchanged": "Configuration unchanged",
        # 配置输入提示
        "configure_gitlab_connection": "Configure GitLab Connection",
        "gitlab_access_token": "GitLab Access Token",
        "env_token_detected": "Environment variable GITLAB_TOKEN detected",
        "env_and_config_token_detected": "Both environment variable GITLAB_TOKEN and config file token detected",
        "token_source_choice": "Which token to use",
        "use_env_token": "Use environment variable token?",
        "enter_new_token": "Enter new GitLab access token",
        "configure_ai_provider": "Configure AI Provider",
        "use_claude_code_auth": "Use Claude Code authentication? (Recommended)",
        "claude_code_authenticated": "Claude Code is authenticated",
        "claude_code_not_authenticated": "Claude Code is not authenticated",
        "login_claude_code_now": "Login to Claude Code now?",
        "claude_code_not_installed": "Claude Code not installed, using API key mode",
        "anthropic_api_key": "Anthropic API Key",
        "google_api_key": "Google API Key",
        "configure_repository_management": "Configure Repository Management",
        "auto_clone_for_issues": "Auto clone repositories for issues?",
        # 测试连接
        "test_gitlab_connection": "Test GitLab connection?",
        "gitlab_connection_test_success": "GitLab connection test successful!",
        "gitlab_connection_test_failed": "GitLab connection test failed!",
        # AI功能相关
        "analyzing_issue": "Analyzing Issue #{id} with Claude...",
        "generating_plan": "Generating development plan for Issue #{id}...",
        "issue_analysis_result": "Issue Analysis Result:",
        "development_plan": "Development Plan:",
        "analysis_failed": "Analysis failed",
        "plan_generation_failed": "Plan generation failed",
        "save_plan_to_file": "Save development plan to file?",
        "plan_saved_to": "Development plan saved to",
        "claude_code_not_authenticated_hint": 'Claude Code not authenticated, please run "claude auth login" first',
        "api_key_mode_not_implemented": "API key mode analysis/planning not implemented yet",
        "switch_to_claude_code_hint": "Use 'gitlab-workflow config' to switch to Claude Code mode",
        # 错误消息
        "config_error": "Configuration error",
        "please_run_config": 'Please run "gitlab-workflow config" to configure',
        "issue_analysis_failed": "Failed to analyze issue",
        "plan_generation_error": "Failed to generate development plan",
        "issue_details_fetch_failed": "Failed to fetch issue details",
        "issues_fetch_failed": "Failed to fetch issues",
        "projects_fetch_failed": "Failed to fetch project list",
        # 配置错误消息
        "gitlab_url_not_configured": "GitLab URL not configured",
        "gitlab_token_missing": "GitLab Token not configured",
        "claude_code_not_available": "Claude Code command not available, please install Claude Code CLI",
        "claude_code_auth_required": 'Claude Code not authenticated, please run "claude auth login"',
        "api_key_not_configured": "{provider} API Key not configured",
        # 命令描述
        "cmd_config_desc": "Configure GitLab Workflow Agent",
        "cmd_list_issues_desc": "List assigned issues",
        "cmd_show_issue_desc": "Show issue details",
        "cmd_list_projects_desc": "List related projects",
        "cmd_analyze_issue_desc": "Analyze issue with Claude and generate suggestions",
        "cmd_generate_plan_desc": "Generate detailed development plan for issue",
        # 选项描述
        "opt_state_desc": "Issue state (opened/closed/all)",
        "opt_labels_desc": "Label filter (comma-separated)",
        "opt_limit_desc": "Maximum display count",
        "opt_project_id_desc": "Specify project ID (can be used multiple times)",
        "opt_author_desc": "Show issues you created instead of assigned to you",
        "opt_issue_id_desc": "Issue ID",
        "opt_owned_desc": "Show only owned projects",
        # CLI配置界面
        "run_login_command": "Please run in a new terminal: claude auth login",
        "continue_after_login": "Press Enter after login is complete",
        "configuration_saved_to": "Configuration saved to",
        "skip_format_issue": "Skipping issue formatting",
        "skip_format_project": "Skipping project formatting",
        "issue_plan_header": "Issue #{id} Development Plan",
        "project_prefix": "**Project**: ",
        "title_prefix": "**Title**: ",
        # 其他
        "language": "Language",
        "language_set_to": "Language set to: {lang}",
    },
    "zh": {
        # 通用消息
        "success": "成功",
        "error": "错误",
        "warning": "警告",
        "info": "信息",
        "config_saved": "配置已保存到",
        "config_validation_passed": "配置验证通过",
        "config_validation_failed": "配置验证失败",
        # GitLab连接
        "gitlab_connected": "成功连接到GitLab",
        "gitlab_connection_failed": "连接GitLab失败",
        "current_user": "当前用户",
        # Issues相关
        "fetching_assigned_issues": "正在获取分配给你的issues...",
        "fetching_authored_issues": "正在获取你创建的issues...",
        "no_assigned_issues_found": "没有找到分配给你的issues",
        "no_authored_issues_found": "没有找到你创建的issues",
        "assigned_issues_title": "分配给你的Issues",
        "authored_issues_title": "你创建的Issues",
        "issue_not_found": "未找到ID为{id}的issue",
        "multiple_issues_found": "找到多个ID为{id}的issue，请指定项目ID:",
        "show_issue_details_hint": '使用 "gitlab-workflow show-issue --issue-id <ID>" 查看详细信息',
        # Issue详情
        "issue_title": "标题",
        "issue_project": "项目",
        "issue_state": "状态",
        "issue_author": "作者",
        "issue_assignee": "分配给",
        "issue_labels": "标签",
        "issue_created_at": "创建时间",
        "issue_updated_at": "更新时间",
        "issue_link": "链接",
        "issue_description": "描述",
        "no_labels": "无",
        # 表格列标题
        "table_id": "ID",
        "table_project": "项目",
        "table_title": "标题",
        "table_state": "状态",
        "table_labels": "标签",
        "table_created": "创建时间",
        "table_name": "名称",
        "table_path": "路径",
        "table_description": "描述",
        # 项目相关
        "fetching_projects": "正在获取项目列表...",
        "no_projects_found": "没有找到相关项目",
        "projects_title": "项目列表",
        # 配置相关
        "gitlab_workflow_config": "GitLab工作流代理配置",
        "current_config": "当前配置",
        "gitlab_url": "GitLab URL",
        "gitlab_token_configured_file": "GitLab Token: 已配置 (配置文件)",
        "gitlab_token_configured_env": "GitLab Token: 已配置 (环境变量)",
        "gitlab_token_not_configured": "GitLab Token: 未设置",
        "ai_provider": "AI提供商",
        "ai_auth_claude_code": "AI认证: 使用Claude Code",
        "ai_auth_api_key": "AI认证: 已配置API密钥",
        "ai_auth_not_configured": "AI认证: 未配置",
        "auto_clone_enabled": "自动克隆仓库: 是",
        "auto_clone_disabled": "自动克隆仓库: 否",
        "repository_base_path": "仓库基础路径",
        "modify_config_prompt": "是否修改配置?",
        "config_unchanged": "配置保持不变",
        # 配置输入提示
        "configure_gitlab_connection": "配置GitLab连接",
        "gitlab_access_token": "GitLab访问令牌",
        "env_token_detected": "检测到环境变量GITLAB_TOKEN",
        "env_and_config_token_detected": "检测到环境变量GITLAB_TOKEN和配置文件中都有token",
        "token_source_choice": "使用哪个token",
        "use_env_token": "使用环境变量中的token?",
        "enter_new_token": "请输入新的GitLab访问令牌",
        "configure_ai_provider": "配置AI提供商",
        "use_claude_code_auth": "使用Claude Code认证? (推荐)",
        "claude_code_authenticated": "Claude Code已认证",
        "claude_code_not_authenticated": "Claude Code未认证",
        "login_claude_code_now": "现在登录Claude Code?",
        "claude_code_not_installed": "Claude Code未安装，使用API密钥模式",
        "anthropic_api_key": "Anthropic API密钥",
        "google_api_key": "Google API密钥",
        "configure_repository_management": "配置仓库管理",
        "auto_clone_for_issues": "是否自动为issue克隆仓库?",
        # 测试连接
        "test_gitlab_connection": "测试GitLab连接?",
        "gitlab_connection_test_success": "GitLab连接测试成功!",
        "gitlab_connection_test_failed": "GitLab连接测试失败!",
        # AI功能相关
        "analyzing_issue": "正在使用Claude分析Issue #{id}...",
        "generating_plan": "正在生成Issue #{id}的开发计划...",
        "issue_analysis_result": "Issue分析结果:",
        "development_plan": "开发计划:",
        "analysis_failed": "分析失败",
        "plan_generation_failed": "生成计划失败",
        "save_plan_to_file": "保存开发计划到文件?",
        "plan_saved_to": "开发计划已保存到",
        "claude_code_not_authenticated_hint": 'Claude Code未认证，请先运行 "claude auth login"',
        "api_key_mode_not_implemented": "当前配置使用API密钥模式，尚未实现API密钥模式的issue分析功能",
        "switch_to_claude_code_hint": '使用 "gitlab-workflow config" 切换到Claude Code模式以使用分析功能',
        # 错误消息
        "config_error": "配置错误",
        "please_run_config": '请运行 "gitlab-workflow config" 进行配置',
        "issue_analysis_failed": "分析issue失败",
        "plan_generation_error": "生成开发计划失败",
        "issue_details_fetch_failed": "获取issue详情失败",
        "issues_fetch_failed": "获取issues失败",
        "projects_fetch_failed": "获取项目列表失败",
        # 配置错误消息
        "gitlab_url_not_configured": "GitLab URL 未配置",
        "gitlab_token_missing": "GitLab Token 未配置",
        "claude_code_not_available": "Claude Code命令不可用，请安装Claude Code CLI",
        "claude_code_auth_required": 'Claude Code未认证，请运行 "claude auth login"',
        "api_key_not_configured": "{provider} API Key 未配置",
        # 命令描述
        "cmd_config_desc": "配置GitLab工作流代理",
        "cmd_list_issues_desc": "列出分配给你的issues",
        "cmd_show_issue_desc": "显示issue详细信息",
        "cmd_list_projects_desc": "列出相关项目",
        "cmd_analyze_issue_desc": "使用Claude分析issue并生成开发建议",
        "cmd_generate_plan_desc": "为issue生成详细的开发计划",
        # 选项描述
        "opt_state_desc": "Issue状态 (opened/closed/all)",
        "opt_labels_desc": "标签过滤 (逗号分隔)",
        "opt_limit_desc": "最大显示数量",
        "opt_project_id_desc": "指定项目ID (可多次使用)",
        "opt_author_desc": "显示你创建的issues而不是分配给你的",
        "opt_issue_id_desc": "Issue ID",
        "opt_owned_desc": "只显示拥有的项目",
        # CLI配置界面
        "run_login_command": "请在新终端中运行: claude auth login",
        "continue_after_login": "登录完成后按回车继续",
        "configuration_saved_to": "配置已保存到",
        "skip_format_issue": "跳过格式化issue",
        "skip_format_project": "跳过格式化项目",
        "issue_plan_header": "Issue #{id} 开发计划",
        "project_prefix": "**项目**: ",
        "title_prefix": "**标题**: ",
        # 其他
        "language": "语言",
        "language_set_to": "语言设置为: {lang}",
    },
}


class I18n:
    """国际化工具类"""

    def __init__(self, language="en"):
        self.language = language

    def get(self, key: str, **kwargs) -> str:
        """获取本地化消息"""
        message = MESSAGES.get(self.language, MESSAGES["en"]).get(key, key)
        if kwargs:
            return message.format(**kwargs)
        return message

    def set_language(self, language: str) -> None:
        """设置语言"""
        if language in MESSAGES:
            self.language = language

    def get_available_languages(self) -> list:
        """获取支持的语言列表"""
        return list(MESSAGES.keys())


# 全局实例
_i18n_instance = I18n()


def get_i18n() -> I18n:
    """获取国际化实例"""
    return _i18n_instance


def _(key: str, **kwargs) -> str:
    """快捷方式获取本地化消息"""
    return _i18n_instance.get(key, **kwargs)
