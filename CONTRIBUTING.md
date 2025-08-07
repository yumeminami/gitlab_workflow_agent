# 贡献指南

感谢您对 GitLab Workflow Agent 项目的贡献！

## 开发环境设置

### 1. 克隆项目

```bash
git clone <repository-url>
cd gitlab-workflow-agent
```

### 2. 创建虚拟环境

```bash
# 使用 Makefile（推荐）
make venv

# 或手动创建
python -m venv .venv
```

### 3. 激活虚拟环境

```bash
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 4. 安装开发依赖

```bash
make install-dev
```

### 5. 安装 pre-commit 钩子

```bash
make pre-commit-install
```

## 开发工具

项目使用 Makefile 提供便捷的开发命令：

### 代码质量命令

```bash
# 格式化代码
make format

# 检查代码风格
make lint

# 运行所有检查（代码风格、类型检查、安全扫描）
make check
```

### Pre-commit 钩子

```bash
# 运行所有 pre-commit 钩子
make pre-commit-run
```

### 测试

```bash
# 运行测试
make test
```

### 清理

```bash
# 清理临时文件
make clean

# 删除虚拟环境
make clean-venv
```

### 查看所有可用命令

```bash
make help
```

## 代码规范

项目使用以下工具确保代码质量：

### 代码格式化和检查
- **Ruff**: 负责代码格式化、导入排序和代码风格检查
  - 配置文件：`pyproject.toml` 中的 `[tool.ruff]` 部分
  - 使用双引号、100字符行长度
  - 支持中文注释和字符串

### 类型检查
- **MyPy**: 静态类型检查
  - 使用现代 Python 类型语法（如 `list[str]` 而非 `List[str]`）
  - 配置为忽略缺失的导入和非严格可选项

### 安全扫描
- **Bandit**: 安全漏洞扫描
  - 排除测试目录
  - 配置跳过项目特定的误报

### Git 钩子
- **Pre-commit**: 提交前自动运行代码检查
  - 自动格式化代码
  - 检查YAML、TOML、JSON文件
  - 修复文件结尾和空白字符
  - 运行安全扫描

## 提交规范

### 提交信息格式

使用清晰的提交信息：

```
<type>: <description>

[optional body]
```

类型示例：
- `feat`: 新功能
- `fix`: 修复问题
- `docs`: 文档更新
- `style`: 代码格式（不影响功能）
- `refactor`: 代码重构
- `test`: 添加测试
- `chore`: 构建过程或工具变更

### Pre-commit 检查

提交时会自动运行以下检查：
1. Ruff 代码格式化和风格检查
2. 文件格式检查（删除尾随空白、修复文件结尾等）
3. YAML/TOML/JSON 文件验证
4. 安全漏洞扫描
5. 类型检查

如果检查失败，请修复问题后重新提交。

## 项目结构

```
gitlab_workflow_agent/
├── gitlab_workflow_agent/          # 主要源代码
│   ├── cli/                       # CLI 接口
│   ├── core/                      # 核心功能
│   └── utils/                     # 工具模块
├── tests/                         # 测试文件
├── .pre-commit-config.yaml        # Pre-commit 配置
├── pyproject.toml                 # 项目配置和依赖
├── Makefile                       # 开发命令
└── README.md                      # 项目说明
```

## 国际化支持

项目支持英文和中文界面：

- 所有用户可见的字符串应使用 `_()` 函数进行国际化
- 消息定义在 `gitlab_workflow_agent/utils/i18n.py` 中
- 中文注释和文档字符串是允许的
- Ruff 配置已忽略中文字符的警告

## 测试

### 运行测试

```bash
make test
```

### 编写测试

- 测试文件放在 `tests/` 目录
- 使用 pytest 框架
- 测试文件名以 `test_` 开头

## 发布流程

1. 确保所有测试通过
2. 更新版本号
3. 更新 CHANGELOG
4. 创建 Pull Request
5. 代码审查
6. 合并到主分支

## 获取帮助

- 查看项目 Issues 页面
- 阅读现有代码和文档
- 运行 `make help` 查看可用命令

感谢您的贡献！🎉
