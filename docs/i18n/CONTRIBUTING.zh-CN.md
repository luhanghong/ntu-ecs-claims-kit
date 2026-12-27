# 贡献指南

<p><a href="../../CONTRIBUTING.md">English</a> | <b>简体中文</b></p>

感谢你的关注。本指南说明如何反馈问题、如何提出改动，以及每项改动都须遵守的规则。

> [!WARNING]
> 切勿在 issue、pull request、文件或提交信息中包含真实收据、报销单汇总，或取自其中的标识信息（Claim ID、发票号、订单号、账号、姓名）。请使用虚构值，例如 `GE00000000`。

参与本项目即表示你同意遵守[行为准则](../../CODE_OF_CONDUCT.md)。安全或隐私问题请按 [SECURITY.md](../../SECURITY.md) 所述私下报告，切勿写进普通 issue。

## 参与方式

- **反馈问题**：提交 issue，写明版本或提交、技能与步骤、所用的智能体工具、实际结果和预期结果。ECS 页面的行为与技能描述不符时，请说明你看到的情况，并去除截图中的个人数据。
- **提出建议**：涉及报销单布局或技能的改动，请先开 issue，在动手前商定方案。
- **Pull request**：欢迎任何人从不含报销单的 fork 提交。小修正无需先开 issue。
- **提问**：直接提交 issue；本项目没有单独的论坛。

## 开发环境

> [!NOTE]
> 需要 git 2.22 或更高版本、Python 3.10 或更高版本，以及能读取 `AGENTS.md` 与 `.agents/skills` 的智能体工具。conda 环境是可选的：脚本只使用标准库。在 Windows 上需启用链接（开启开发者模式），使 `.claude/skills` 检出为链接；已有的检出可执行 `git config core.symlinks true`，再执行 `rm .claude/skills && git checkout -- .claude/skills`。

先在 GitHub 上 fork 本仓库，然后执行：

```bash
git clone -c core.symlinks=true https://github.com/<your-account>/ntu-ecs-claims-kit.git
cd ntu-ecs-claims-kit
# 可选
conda env create -f environment.yml
conda activate ntu-ecs-claims-kit_env_py314
```

本仓库没有构建或测试命令，由“提交 pull request 前的检查”中的各项代替。

## 工作流程

1. 在你的 fork 中，创建按 [Conventional Branch](https://conventionalbranch.org/) 命名的分支，例如 `bugfix/receipt-type-rule`。
2. 每个 pull request 只包含一项逻辑改动，并完成下方的检查。
3. 向 `main` 发起 pull request，标题遵循 [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) 格式 `<type>(<scope>): <subject>`。请说明改了什么、为什么改，并链接它解决的 issue。
4. 维护者审阅后以 merge commit 方式合并，该合并提交使用 pull request 的标题和描述。你分支内的各个提交会原样进入 `main`，因此每个提交都须遵循同样的格式，且不得包含真实数据，即使后续提交已将其删除也不行。

工作流为 GitHub flow：对 `main` 的每项改动都通过 pull request 进行，维护者也不例外。禁止对 `main` 强制推送或改写历史；唯一的例外是移除误公开的个人数据，且每次都须由维护者批准。

## 版本发布

当已合并的改动值得更新时，由维护者发布新版本；你无需修改版本号或打标签。版本号为 0.x 期间，修复会提升末位数字，新增功能或改变报销单结构、规则会提升中间数字。[更新说明](https://github.com/luhanghong/ntu-ecs-claims-kit/releases)列出每个版本的改动，以及模板副本更新时需要做什么。

## 改动规则

- **报销单**：遵循 `.agents/skills/ecs-prepare-claim/SKILL.md`：每条记录在报销单根目录保留一份规范文件，命名为 `YYYY-MM-DD-Record-ID.ext`；不同的记录绝不合并；每个报销单一份 `claim-summary.md`。
- **技能**：只写实际观察到的 ECS 行为，并保留 Hard rules 与各个 gate。只有你自己需要的规则应放在你自己的 `config/local-rules.md` 中。
- **ECS**：`ECS` 是固定缩写，不要展开或改写。
- **产出物**：代码、注释、技能和仓库内文档一律使用英文且仅限 ASCII。README 与 CONTRIBUTING 文件及其译文是例外（可用非英文文本，README 文件可用 emoji），见 `AGENTS.md`（Conventions）。
- **单一来源**：只编辑规范文件（`AGENTS.md`、`.agents/skills`），不要编辑适配文件（`CLAUDE.md`、`.claude/skills`）。
- **文档随改动更新**：改动使某份文档失准时，在同一改动集中修正它，包括 `README.md` 及 `docs/i18n/` 中的每份译文。

## AI 辅助贡献

你可以使用 AI 工具，也无需说明。你须像对待自己亲手编写的内容一样对改动负责：通读并理解它，并确认其中没有真实报销数据。不要将 AI 工具列为共同作者。

## 提交 pull request 前的检查

- [ ] 改动及其提交信息中没有真实收据、报销单汇总或标识信息。
- [ ] 修改 `check_claim.py` 后，已在虚构的报销单或你私有副本中的报销单上正确运行。
- [ ] 除 README 和 CONTRIBUTING 文件外没有非 ASCII 文本：`LC_ALL=C git grep -nI --untracked '[^[:print:][:space:]]' -- . ':!README.md' ':!CONTRIBUTING.md' ':!docs/i18n'` 没有输出。
- [ ] README 和 CONTRIBUTING 文件与其译文一致。
- [ ] Pull request 标题和每条提交信息都遵循 Conventional Commits。

## 许可

贡献按本项目的 [MIT 许可证](../../LICENSE)接受。
