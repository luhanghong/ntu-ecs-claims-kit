<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../.github/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../../.github/assets/banner-light.svg">
  <img alt="ntu-ecs-claims-kit" src="../../.github/assets/banner-light.svg" width="270">
</picture>

<h1>🧾 NTU ECS 报销工具包</h1>

<p><b>用智能体技能把原始收据整理成 NTU EXPENSE CLAIM SYSTEM（ECS）报销单，并替你录入</b></p>

<p>
  <a href="../../LICENSE"><img alt="License" src="https://img.shields.io/github/license/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="https://www.python.org"><img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="CONTRIBUTING.zh-CN.md"><img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/generate"><img alt="Use this template" src="https://img.shields.io/badge/use%20this-template-2ea44f?logo=github"></a>
  <a href="https://agents.md"><img alt="AGENTS.md" src="https://img.shields.io/badge/AGENTS.md-ready-24292f"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-open%20format-8250df"></a>
</p>

<p>🌐 <a href="../../README.md">English</a> | <b>简体中文</b></p>

</div>

这是一个工作区工具包，供借助 AI 智能体提交 NTU EXPENSE CLAIM SYSTEM（ECS）报销单的人使用。其中的智能体技能负责识别并归档每张收据，为每个报销单写一份 Markdown 汇总，并通过你自己已登录的浏览器会话将报销单录入 ECS。你只需确认内容，不必逐项输入。

> [!IMPORTANT]
> 这是非官方项目，与南洋理工大学没有隶属关系，也未获其认可。你须对自己提交的内容负责，并遵守学校的财务与 IT 政策。

> [!WARNING]
> 收据属于个人数据。公开仓库的 fork 同样是公开的，因此切勿用 fork 存放报销单。请按“快速开始”所述，在**私有**副本中使用。
>
> 你的智能体工具会读取收据，因此收据内容会传给你所用 AI 模型的服务商。开始之前，请先确认你可以分享这些内容。

## ✨ 亮点

- 🧾 **每条记录一个文件**：每张收据只保留一份可直接提交的文件，命名为 `YYYY-MM-DD-Record-ID.ext`，放在报销单根目录；不同的记录绝不合并。
- 📋 **每个报销单一份汇总**：`claim-summary.md` 记录报销单总计，每张收据占一行，可直接录入 ECS。
- ✅ **由你掌控**：每条报销理由和单据类型都由你确认，报销单由你在 ECS 中新建；没有你的明确要求，绝不提交。
- 🤖 **覆盖全流程的技能**：`ecs-prepare-claim` 从原始收据构建报销单，`ecs-add-expenses` 将其录入 ECS 并核对条数与总额。

## 🚀 快速开始

> [!NOTE]
> 需要能读取 `AGENTS.md` 与 `.agents/skills` 的智能体工具、git 2.22 或更高版本，以及 Python 3.10 或更高版本。准备报销单需要能读取 PDF 和图片，并能转换 HEIC 照片；录入报销单需要已登录 ECS、且智能体可以操作的浏览器会话。在 Windows 上，请先开启开发者模式，以便正确检出链接。

1. 选择 **Use this template > Create a new repository**，将可见性设为 **Private**，然后克隆你的副本：

   ```bash
   git clone -c core.symlinks=true https://github.com/<your-account>/<your-copy>.git
   ```

   <details>
   <summary>使用 GitHub CLI</summary>

   ```bash
   gh repo create my-ecs-claims --private --template luhanghong/ntu-ecs-claims-kit
   gh repo clone my-ecs-claims -- -c core.symlinks=true
   ```

   </details>

2. git 默认忽略你的报销单，不会保存它们的副本。请自行备份，或按“配置”一节让 git 跟踪它们。
3. 将原始收据放入 `_inbox/`。
4. 让智能体准备报销单。`ecs-prepare-claim` 技能会识别每条记录，重命名为 `YYYY-MM-DD-Record-ID.ext`，移入报销单目录，并更新 `claim-summary.md`；由你确认它提出的报销理由和单据类型。
5. 先在 ECS 中自行新建报销单，再让智能体录入。`ecs-add-expenses` 技能会逐项录入，并核对条数与总额。它不会新建报销单，只有在你明确要求时才会提交。

## 📖 用法

用日常语言提出要求即可，智能体会选择对应的技能：

| 你可以这样说 | 会发生什么 |
|---|---|
| 用 `_inbox/` 里的收据准备一个报销单 | `ecs-prepare-claim` 归档每张收据，询问不清楚的地方，并用一张表列出报销理由供你确认 |
| 把 `claims/2026-01-31` 录入我打开的 ECS 报销单 | `ecs-add-expenses` 为每张收据录入一项，过程中保存草稿，并将结果与汇总核对 |
| 审核人退回了这个报销单的一项，请修正 | `ecs-add-expenses` 读取退回意见，提出修正方案，并由你决定是否重新提交 |
| 对照 ECS 核查 `claims/2026-01-31` | `ecs-add-expenses` 逐项比对，不改动 ECS 中的任何内容 |

准备好的报销单如下（虚构数据）：

```text
claims/2026-01-31/
  2026-01-15-INV0000001.pdf
  2026-01-20-NO-ID-01.pdf
  claim-summary.md
```

`claim-summary.md` 中每张收据占一行，此处省略了文件、人民币金额和关联编号几列：

| Receipt Date | Record ID | Reason for expense | Amount Paid SGD | Receipt Type |
|---|---|---|---:|---|
| 2026-01-15 | INV0000001 | Purchase of cable ties to support laboratory equipment assembly. | 10.50 | Local Receipt (with GST) |
| 2026-01-20 | NO-ID-01 | Delivery helper charge to support laboratory equipment transport. | 5.00 | No Receipt |

你可以随时自行检查报销单的文件、金额和总额；检查脚本不会改动任何内容：

```bash
python .agents/skills/ecs-prepare-claim/scripts/check_claim.py claims/2026-01-31
```

## ⚙️ 配置

| 文件 | 默认 | 含义 |
|---|---|---|
| `config/local-rules.md` | 不存在 | 你的长期决定，例如看似重复但并非重复的费用；可复制 `config/local-rules.example.md` 开始编写 |
| `claims/.gitignore` | 存在 | 使 git 忽略你的报销单；在私有副本中删除它即可跟踪 |
| `config/.gitignore` | 存在 | 使 git 忽略你自己的规则；在私有副本中删除它即可跟踪 |

## 📦 项目结构

| 路径 | 用途 |
|---|---|
| `claims/YYYY-MM-DD/` | 一个报销单，以 ISO 格式的报销日期命名；包含所有规范收据及 `claim-summary.md`；由技能创建 |
| `_inbox/` | 原始收据的暂存区，在识别和重命名之前存放于此 |
| `config/` | 你的设置，见“配置”一节 |
| `AGENTS.md` | 共享的智能体指令；`CLAUDE.md` 只导入它 |
| `environment.yml` | 本仓库 Python 环境（`ntu-ecs-claims-kit_env_py314`）的 conda 规格文件 |
| `.agents/skills/` | ECS 技能（`ecs-prepare-claim`、`ecs-add-expenses`） |
| `.claude/skills` | 指向 `.agents/skills` 的链接，供 Claude Code 使用 |

每个报销单在其根目录下为每条记录保留一份可直接提交的文件，不创建 `source/` 或 `submission/` 子目录。完整规则见 `.agents/skills/ecs-prepare-claim/SKILL.md`。

## ❓ 常见问题

<details>
<summary>如何更新我的副本？</summary>

通过模板创建的副本不会收到后续更新。[Releases](https://github.com/luhanghong/ntu-ecs-claims-kit/releases) 说明每个版本的改动以及更新时需要做什么。要更新时，请用最新版本的 `.agents/skills/` 和 `AGENTS.md` 替换副本中的对应内容；技能依赖 `AGENTS.md` 中定义的术语。版本号为 0.x 期间，次版本更新可能会改变报销单结构或规则。

</details>

<details>
<summary>为什么 Claude Code 在 Windows 上找不到技能？</summary>

`.claude/skills` 是指向 `.agents/skills` 的链接。没有开启开发者模式和 `core.symlinks` 时，git 会将它检出为普通文件。请开启开发者模式，然后在你的副本中执行：

```bash
git config core.symlinks true
rm .claude/skills && git checkout -- .claude/skills
```

</details>

## 📚 文档

| 主题 | 位置 |
|---|---|
| 智能体指令、目录布局、技能编写 | [`AGENTS.md`](../../AGENTS.md) |
| 报销单布局、命名与汇总规则 | [`ecs-prepare-claim`](../../.agents/skills/ecs-prepare-claim/SKILL.md) |
| 将报销单录入 ECS | [`ecs-add-expenses`](../../.agents/skills/ecs-add-expenses/SKILL.md) |
| 自定义规则示例 | [`config/local-rules.example.md`](../../config/local-rules.example.md) |
| 报销单汇总模板 | [`assets/claim-summary.md`](../../.agents/skills/ecs-prepare-claim/assets/claim-summary.md) |
| 分支与提交 | [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md) |

## 🤝 参与贡献

欢迎提问、提交 issue 和 pull request。请先阅读[贡献指南](CONTRIBUTING.zh-CN.md)，并且切勿包含真实收据或报销数据。

## 🙏 致谢

本仓库基于以下开放格式：

- [AGENTS.md](https://agents.md)：智能体指令的开放格式。
- [Agent Skills](https://agentskills.io)：技能的开放格式。
- [Conventional Commits](https://www.conventionalcommits.org)：提交格式的基础。

## ⚖️ 法律信息

- **许可**：[MIT](../../LICENSE)
- **行为准则**：[Contributor Covenant 3.0](../../CODE_OF_CONDUCT.md)（[官方中文译文](https://www.contributor-covenant.org/zh-cn/version/3/0/code_of_conduct/)）
- **安全**：请按 [SECURITY.md](../../SECURITY.md) 私下报告问题

## ⭐ 星标历史

<a href="https://www.star-history.com/#luhanghong/ntu-ecs-claims-kit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date">
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date" width="600">
  </picture>
</a>
