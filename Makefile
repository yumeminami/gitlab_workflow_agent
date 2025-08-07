# 虚拟环境路径
VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: help venv install install-dev format lint check test clean pre-commit-install pre-commit-run

help:  ## 显示此帮助信息
	@awk 'BEGIN {FS = ":.*##"; printf "\n用法:\n  make \033[36m<target>\033[0m\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

##@ 环境管理
venv:  ## 创建虚拟环境
	python -m venv $(VENV)
	$(PIP) install --upgrade pip

install:  ## 安装包
	$(PIP) install -e .

install-dev:  ## 安装开发依赖
	$(PIP) install -e ".[dev]"

##@ 代码质量
format:  ## 使用 ruff 格式化代码
	$(PYTHON) -m ruff format .
	$(PYTHON) -m ruff check --fix .

lint:  ## 使用 ruff 检查代码
	$(PYTHON) -m ruff check .

check:  ## 运行所有检查（代码风格、类型检查、安全扫描）
	$(PYTHON) -m ruff check .
	$(PYTHON) -m mypy gitlab_workflow_agent
	$(PYTHON) -m bandit -c pyproject.toml -r gitlab_workflow_agent

##@ Pre-commit
pre-commit-install:  ## 安装 pre-commit 钩子
	$(PYTHON) -m pre_commit install

pre-commit-run:  ## 运行所有 pre-commit 钩子
	$(PYTHON) -m pre_commit run --all-files

##@ 测试
test:  ## 运行测试
	$(PYTHON) -m pytest

##@ 维护
clean:  ## 清理临时文件
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +

clean-venv:  ## 删除虚拟环境
	rm -rf $(VENV)
