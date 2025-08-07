# GitLab Workflow Agent

一个基于 AI 的 GitLab 工作流自动化工具，可以自动拉取分配给你的 issues，生成开发计划，并使用 Claude 或 Gemini 实现解决方案。

## 功能特性

- 🔄 **自动拉取 GitLab Issues**: 从配置的 GitLab 项目中获取分配给你的 issues
- 🤖 **AI 代码生成**: 支持 Claude Code 和 Gemini-CLI 完成 issue 开发
- 📁 **仓库管理**: 支持指定仓库路径或重新克隆仓库
- 🔍 **智能代码分析**: 预定义 prompt 自动解析仓库目录结构
- 📋 **开发计划生成**: 在解决 issue 前生成详细的开发计划
- 👀 **计划审查功能**: 支持开发计划的 review 和修改
- 🌍 **国际化支持**: 支持英文和中文界面

## 快速开始

### 安装

```bash
pip install -e .
```

### 配置

首次运行会引导你设置配置：

```bash
gitlab-workflow config
```

设置语言：
```bash
# 设置为英文（默认）
gitlab-workflow config --lang en

# 设置为中文
gitlab-workflow config --lang zh
```

### 使用

```bash
# 拉取并显示分配给你的 issues
gitlab-workflow list-issues

# 查看 issue 详情
gitlab-workflow show-issue --issue-id 123

# 分析 issue
gitlab-workflow analyze-issue --issue-id 123

# 生成指定 issue 的开发计划
gitlab-workflow generate-plan --issue-id 123

# 列出项目
gitlab-workflow list-projects
```

## 配置说明

在 `~/.gitlab-workflow/config.yaml` 中配置：

```yaml
gitlab:
  url: "https://gitlab.example.com"
  token: "your-gitlab-token"

ai:
  provider: "claude"  # 或 "gemini"
  use_claude_code: true
  api_key: "your-api-key"

repositories:
  base_path: "~/workspace"
  auto_clone: true

ui:
  language: "en"  # "en" 或 "zh"
```

## 贡献

如果您想参与项目开发，请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 获取详细的开发指南。

## 许可证

[添加许可证信息]
