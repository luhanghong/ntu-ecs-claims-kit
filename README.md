<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.svg">
  <img alt="ntu-ecs-claims-kit" src=".github/assets/banner-light.svg" width="270">
</picture>

<h1>🧾 NTU ECS Claims Kit</h1>

<p><b>Agent skills that turn raw receipts into NTU EXPENSE CLAIM SYSTEM (ECS) claims and enter them for you</b></p>

<p>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
  <a href="https://github.com/rohanhong/ntu-ecs-claims-kit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/rohanhong/ntu-ecs-claims-kit"></a>
  <a href="https://www.python.org"><img alt="Python" src="https://img.shields.io/badge/python-3.14-3776AB?logo=python&logoColor=white"></a>
  <a href="https://agents.md"><img alt="AGENTS.md" src="https://img.shields.io/badge/AGENTS.md-ready-24292f"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-open%20format-8250df"></a>
</p>

<p>🌐 <b>English</b> | <a href="docs/i18n/README.zh-CN.md">简体中文</a></p>

</div>

A workspace kit for NTU EXPENSE CLAIM SYSTEM (ECS) claims. Its agent skills
identify and file each receipt, write one Markdown summary per claim, and enter
the claim into ECS through your own signed-in browser session.

> [!IMPORTANT]
> This is an unofficial project, not affiliated with or endorsed by Nanyang
> Technological University. You are responsible for what you submit and for
> following the university's finance and IT policies.

> [!WARNING]
> Receipts are personal data. A fork of a public repository is public too, so
> never fork this repository to hold claims. Work in a **private** copy, as
> described under Quick Start.
>
> Your agent tool reads the receipts, so their content reaches the provider of
> the AI model you use. Check that you may share it before you start.

## ✨ Highlights

- 🧾 **One file per record**: every receipt is kept once, submit-ready, as
  `YYYY-MM-DD-Record-ID.ext` in the claim root; distinct records are never
  merged.
- 📋 **One summary per claim**: `claim-summary.md` holds the claim totals and
  one row per receipt, ready to enter into ECS.
- ✅ **You stay in control**: you approve every reason and Receipt Type, you create
  the claim in ECS, and nothing is submitted without your explicit request.
- 🤖 **Skills for the whole flow**: `ecs-prepare-claim` builds a claim from
  raw receipts, and `ecs-add-expenses` enters it into ECS and reconciles
  counts and totals.

## 🚀 Quick Start

> [!NOTE]
> The skills need an agent tool that reads `AGENTS.md` and `.agents/skills`,
> and git 2.22 or later. Preparing a claim needs PDF and image reading and a
> way to convert HEIC photos; entering a claim needs an authenticated ECS
> browser session. The claim checker both skills run needs Python 3.10 or later.
>
> On Windows, turn on Developer Mode and clone with
> `git clone -c core.symlinks=true <url>`; otherwise the `.claude/skills` link is
> checked out as a plain file and Claude Code finds no skills.

1. On GitHub, choose **Use this template > Create a new repository** and set
   its visibility to **Private**. Clone your copy.
2. Claims are ignored by git by default, so git keeps no copy of them: back
   them up yourself. To track them in your private copy instead, delete
   `claims/.gitignore`; to track your own rules, `config/.gitignore`.
3. Drop raw receipts into `_inbox/`.
4. Run the `ecs-prepare-claim` skill to identify each record, rename it to
   `YYYY-MM-DD-Record-ID.ext`, move it into the claim directory, and update
   `claim-summary.md`; approve the proposed reasons and Receipt Types.
5. Create the claim in ECS yourself, then run the `ecs-add-expenses` skill to
   enter the claim into it and reconcile counts and totals. The skill never
   creates a claim, and submits one only on your explicit request.

A copy made from the template does not receive later changes. The
[releases](https://github.com/rohanhong/ntu-ecs-claims-kit/releases) say what
changed and what to do when updating. To update, replace the `.agents/skills/`
and `AGENTS.md` of your copy with those of the latest release; the skills rely
on terms that `AGENTS.md` defines. While the version is 0.x, a minor release
can change the claim layout or the rules.

## 📦 Project Structure

| Path | Purpose |
|---|---|
| `claims/YYYY-MM-DD/` | One claim, named by its ISO claim date; holds every canonical receipt plus `claim-summary.md`; created by the skill and ignored through `claims/.gitignore` |
| `_inbox/` | Staging area for raw incoming receipts before they are identified and renamed |
| `config/local-rules.md` | Optional: your standing decisions, such as charges that look like duplicates but are not; copy `config/local-rules.example.md` to start |
| `AGENTS.md` | Shared agent instructions; `CLAUDE.md` only imports it |
| `environment.yml` | Conda spec for the repository's Python env (`ntu-ecs-claims-kit_env_py314`) |
| `.agents/skills/` | ECS skills (`ecs-prepare-claim`, `ecs-add-expenses`) |
| `.claude/skills` | Link to `.agents/skills` for Claude Code |

Each claim keeps one submit-ready file per record directly in the claim root.
No `source/` or `submission/` subdirectories are created. See
`.agents/skills/ecs-prepare-claim/SKILL.md` for the full rules.

## 🧩 Conventions

- Commits and branching follow `.gitmessage` (`Workflow: github-flow`,
  `Adopted: Variant C`). Run
  `git config commit.template .gitmessage` once per clone.
- `ECS` is a fixed abbreviation; do not expand or rewrite it.

## 📚 Documentation

| Topic | Where |
|---|---|
| Agent instructions, layout, skill authoring | [`AGENTS.md`](AGENTS.md) |
| Claim layout, naming, and summary rules | [`ecs-prepare-claim`](.agents/skills/ecs-prepare-claim/SKILL.md) |
| Entering a claim into ECS | [`ecs-add-expenses`](.agents/skills/ecs-add-expenses/SKILL.md) |
| Claim summary template | [`assets/claim-summary.md`](.agents/skills/ecs-prepare-claim/assets/claim-summary.md) |
| Commit format, workflow variant, branch naming | [`.gitmessage`](.gitmessage) |

## 🤝 Contributing

Issues and pull requests are welcome. Read the [Contributing guide](CONTRIBUTING.md)
first, and never include real receipts or claim data.

## 🙏 Acknowledgements

The repository builds on these open formats:

- [AGENTS.md](https://agents.md): the open format for agent instructions.
- [Agent Skills](https://agentskills.io): the open format for skills.
- [Conventional Commits](https://www.conventionalcommits.org): the basis of the commit format.

## ⚖️ Legal

- **License**: [MIT](LICENSE)
- **Code of Conduct**: [Contributor Covenant 3.0](CODE_OF_CONDUCT.md)
- **Security**: report problems privately per [SECURITY.md](SECURITY.md)
