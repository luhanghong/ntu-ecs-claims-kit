<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.svg">
  <img alt="ntu-ecs-claims-kit" src=".github/assets/banner-light.svg" width="270">
</picture>

<h1>🧾 NTU ECS Claims Kit</h1>

<p><b>Agent skills that turn raw receipts into NTU EXPENSE CLAIM SYSTEM (ECS) claims and enter them for you</b></p>

<p>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/releases"><img alt="Release" src="https://img.shields.io/github/v/release/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="https://www.python.org"><img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/luhanghong/ntu-ecs-claims-kit"></a>
  <a href="CONTRIBUTING.md"><img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen"></a>
  <a href="https://github.com/luhanghong/ntu-ecs-claims-kit/generate"><img alt="Use this template" src="https://img.shields.io/badge/use%20this-template-2ea44f?logo=github"></a>
  <a href="https://agents.md"><img alt="AGENTS.md" src="https://img.shields.io/badge/AGENTS.md-ready-24292f"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-open%20format-8250df"></a>
</p>

<p>🌐 <b>English</b> | <a href="docs/i18n/README.zh-CN.md">简体中文</a></p>

</div>

A workspace kit for anyone who files NTU EXPENSE CLAIM SYSTEM (ECS) claims with
the help of an AI agent. Its agent skills identify and file each receipt, write
one Markdown summary per claim, and enter the claim into ECS through your own
signed-in browser session. You approve the claim instead of typing every item.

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
> Requires an agent tool that reads `AGENTS.md` and `.agents/skills`, git 2.22 or
> later, and Python 3.10 or later. Preparing a claim needs PDF and image reading
> and a way to convert HEIC photos; entering a claim needs an authenticated ECS
> browser session that the agent can control. On Windows, turn on Developer Mode
> first, so that links are checked out.

1. Choose **Use this template > Create a new repository**, set its visibility to
   **Private**, and clone your copy:

   ```bash
   git clone -c core.symlinks=true https://github.com/<your-account>/<your-copy>.git
   ```

   <details>
   <summary>With the GitHub CLI</summary>

   ```bash
   gh repo create my-ecs-claims --private --template luhanghong/ntu-ecs-claims-kit
   gh repo clone my-ecs-claims -- -c core.symlinks=true
   ```

   </details>

2. Git ignores your claims by default and keeps no copy of them, so back them up
   yourself, or let git track them as described under Configuration.
3. Drop raw receipts into `_inbox/`.
4. Ask your agent to prepare the claim. The `ecs-prepare-claim` skill identifies
   each record, renames it to `YYYY-MM-DD-Record-ID.ext`, moves it into the claim
   directory, and updates `claim-summary.md`; you approve the proposed reasons and
   Receipt Types.
5. Create the claim in ECS yourself, then ask your agent to enter it. The
   `ecs-add-expenses` skill enters each item and reconciles counts and totals. It
   never creates a claim, and submits one only on your explicit request.

## 📖 Usage

Ask in plain language; the agent picks the skill:

| You say | What happens |
|---|---|
| Prepare a claim from the receipts in `_inbox/` | `ecs-prepare-claim` files each receipt, asks about anything unclear, and shows one table of reasons for you to approve |
| Enter `claims/2026-01-31` into the ECS claim I have open | `ecs-add-expenses` enters one item per receipt, saves drafts as it goes, and compares the result with the summary |
| The verifier sent back an item of this claim, fix it | `ecs-add-expenses` reads the comments, proposes the correction, and leaves the resubmission to you |
| Audit `claims/2026-01-31` against ECS | `ecs-add-expenses` compares every item without changing anything in ECS |

A prepared claim looks like this (made-up data):

```text
claims/2026-01-31/
  2026-01-15-INV0000001.pdf
  2026-01-20-NO-ID-01.pdf
  claim-summary.md
```

`claim-summary.md` holds one row per receipt, shown here without the file, CNY,
and related-ID columns:

| Receipt Date | Record ID | Reason for expense | Amount Paid SGD | Receipt Type |
|---|---|---|---:|---|
| 2026-01-15 | INV0000001 | Purchase of cable ties to support laboratory equipment assembly. | 10.50 | Local Receipt (with GST) |
| 2026-01-20 | NO-ID-01 | Delivery helper charge to support laboratory equipment transport. | 5.00 | No Receipt |

Check a claim's files, amounts, and totals yourself at any time; the checker
changes nothing:

```bash
python .agents/skills/ecs-prepare-claim/scripts/check_claim.py claims/2026-01-31
```

## ⚙️ Configuration

| File | Default | Meaning |
|---|---|---|
| `config/local-rules.md` | absent | Your standing decisions, such as charges that look like duplicates but are not; copy `config/local-rules.example.md` to start |
| `claims/.gitignore` | present | Keeps your claims out of git; delete it in your private copy to track them |
| `config/.gitignore` | present | Keeps your local rules out of git; delete it in your private copy to track them |

## 📦 Project Structure

| Path | Purpose |
|---|---|
| `claims/YYYY-MM-DD/` | One claim, named by its ISO claim date; holds every canonical receipt plus `claim-summary.md`; created by the skill |
| `_inbox/` | Staging area for raw incoming receipts before they are identified and renamed |
| `config/` | Your settings, described under Configuration |
| `AGENTS.md` | Shared agent instructions; `CLAUDE.md` only imports it |
| `environment.yml` | Conda spec for the repository's Python env (`ntu-ecs-claims-kit_env_py314`) |
| `.agents/skills/` | ECS skills (`ecs-prepare-claim`, `ecs-add-expenses`) |
| `.claude/skills` | Link to `.agents/skills` for Claude Code |

Each claim keeps one submit-ready file per record directly in the claim root.
No `source/` or `submission/` subdirectories are created. See
`.agents/skills/ecs-prepare-claim/SKILL.md` for the full rules.

## ❓ FAQ

<details>
<summary>How do I update my copy?</summary>

A copy made from the template does not receive later changes. The
[releases](https://github.com/luhanghong/ntu-ecs-claims-kit/releases) say what
changed and what to do when updating. To update, replace the `.agents/skills/`
and `AGENTS.md` of your copy with those of the latest release; the skills rely
on terms that `AGENTS.md` defines. While the version is 0.x, a minor release
can change the claim layout or the rules.

</details>

<details>
<summary>Why does Claude Code find no skills on Windows?</summary>

`.claude/skills` is a link to `.agents/skills`. Without Developer Mode and
`core.symlinks`, git checks it out as a plain file. Turn on Developer Mode, then
run this in your copy:

```bash
git config core.symlinks true
rm .claude/skills && git checkout -- .claude/skills
```

</details>

## 📚 Documentation

| Topic | Where |
|---|---|
| Agent instructions, layout, skill authoring | [`AGENTS.md`](AGENTS.md) |
| Claim layout, naming, and summary rules | [`ecs-prepare-claim`](.agents/skills/ecs-prepare-claim/SKILL.md) |
| Entering a claim into ECS | [`ecs-add-expenses`](.agents/skills/ecs-add-expenses/SKILL.md) |
| Example of local rules | [`config/local-rules.example.md`](config/local-rules.example.md) |
| Claim summary template | [`assets/claim-summary.md`](.agents/skills/ecs-prepare-claim/assets/claim-summary.md) |
| Commit format, workflow variant, branch naming | [`.gitmessage`](.gitmessage) |

## 🤝 Contributing

Issues, questions, and pull requests are welcome. Read the
[Contributing guide](CONTRIBUTING.md) first, and never include real receipts or
claim data.

## 🙏 Acknowledgements

The repository builds on these open formats:

- [AGENTS.md](https://agents.md): the open format for agent instructions.
- [Agent Skills](https://agentskills.io): the open format for skills.
- [Conventional Commits](https://www.conventionalcommits.org): the basis of the commit format.

## ⚖️ Legal

- **License**: [MIT](LICENSE)
- **Code of Conduct**: [Contributor Covenant 3.0](CODE_OF_CONDUCT.md)
- **Security**: report problems privately per [SECURITY.md](SECURITY.md)

## ⭐ Star History

<a href="https://www.star-history.com/#luhanghong/ntu-ecs-claims-kit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date">
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=luhanghong/ntu-ecs-claims-kit&type=Date" width="600">
  </picture>
</a>
