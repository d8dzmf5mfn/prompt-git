# Prompt Git

Prompt Git 是一个本地优先、文本驱动的 Codex 插件 MVP，用于把 Prompt 作为可版本化资产来管理，并通过 Skill 路由到工程与产品场景。

## 核心能力

- 以 Markdown 文件沉淀 Prompt 资产
- 通过 `skills/` 对工程和产品任务进行路由
- 在执行前预览所选 Prompt，先给出计划摘要
- 在用户修改 Prompt 时，只生成 diff 建议，不自动回写资产

## Prompt 存放位置

首版 Prompt 资产全部存在仓库的 `prompts/` 目录下：

- `prompts/engineering/code_review.md`：代码审查模板
- `prompts/engineering/debug_analysis.md`：调试分析模板
- `prompts/product/prd_breakdown.md`：PRD 拆解模板
- `prompts/product/roadmap_planning.md`：路线图规划模板

安装到 Codex App 后，这些 Prompt 仍然作为本地插件文件存在，不会被上传到外部服务。Skill 只读取这些 Markdown 资产，并在需要修改时生成 diff 建议。

## 仓库结构

```text
.codex-plugin/plugin.json      # 插件清单
skills/                        # 路由技能
prompts/                       # Prompt 资产库
scripts/                       # 本地选择、预览、diff 辅助脚本
docs/                          # 计划书与验收文档
examples/                      # 演示输入与编辑示例
tests/                         # MVP 验证测试
```

## 安装到 Codex App

本项目是一个本地 Codex 插件。推荐通过个人 marketplace 安装：

1. 将插件目录放入个人 marketplace 的 `plugins/prompt-git/`。
2. 确保个人 marketplace 中存在 `prompt-git` 条目。
3. 使用 Codex 插件安装命令安装 `prompt-git@personal`。
4. 新开一个 Codex 线程，让 App 重新加载插件技能。

如果使用本仓库进行开发，更新后需要重新安装插件，确保 Codex App 获取最新的 manifest、Skill 和 Prompt 文件。

## 快速开始

### 1. 运行测试

```bash
python3 -m unittest discover -s tests -v
```

### 2. 选择 Prompt

```bash
python3 scripts/select_prompt.py engineering "请帮我做安全和性能代码审查"
python3 scripts/select_prompt.py product "帮我拆解需求并输出PRD"
```

### 3. 预览 Prompt

```bash
python3 scripts/preview_prompt.py prompts/engineering/code_review.md
```

### 4. 生成更新建议

```bash
python3 scripts/suggest_update.py \
  prompts/engineering/debug_analysis.md \
  examples/edited_debug_analysis.md
```

## 标准演示路径

1. 用户触发工程或产品 Skill
2. Skill 使用 `select_prompt.py` 选出最匹配的 Prompt
3. Skill 使用 `preview_prompt.py` 展示结构化 Prompt 内容
4. 代理先输出计划摘要，再进入正式执行
5. 如果用户修改 Prompt，使用 `suggest_update.py` 生成 unified diff
6. 人工决定是否将该 diff 纳入 Prompt 资产库

## 首版范围

- 已交付：
  - 工程路由 Skill
  - 产品路由 Skill
  - 4 个示例 Prompt 模板
  - 3 个 Python 脚本
  - 中文正式项目计划书
- 未纳入 MVP：
  - MCP Server
  - App Connector
  - 自动 Git 提交
  - 遥测与分析后台
  - 图形界面

## 后续扩展建议

- 为每个分类增加索引和评分规则
- 增加 Prompt 生命周期治理规则
- 接入 MCP 检索和文档上下文
- 增加更细分的团队模板库
