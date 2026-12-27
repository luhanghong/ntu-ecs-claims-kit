# Contributing

<p><b>English</b> | <a href="docs/i18n/CONTRIBUTING.zh-CN.md">简体中文</a></p>

Thanks for your interest. This guide covers how to report a problem, how to
propose a change, and the rules every change follows.

> [!WARNING]
> Never put real receipts, claim summaries, or identifiers taken from them
> (claim IDs, invoice, order, or account numbers, names) in an issue, a pull
> request, a file, or a commit message. Use made-up values such as `GE00000000`.

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
Report security or privacy problems privately as described in
[SECURITY.md](SECURITY.md), never in an ordinary issue.

## Ways to Contribute

- **Report a problem**: open an issue naming the release or commit, the skill
  and step, the agent tool you used, what happened, and what you expected. When an ECS page behaves
  differently from the skill, describe what you saw, with personal data removed
  from any screenshot.
- **Suggest a change**: open an issue first for a change to the claim layout
  or the skills, so the approach can be agreed before it is made.
- **Pull requests**: welcome from anyone, from a fork that holds no claims.
  Small fixes need no issue first.
- **Ask a question**: open an issue; there is no separate forum.

## Development Setup

> [!NOTE]
> Requires git 2.22 or later, Python 3.10 or later, and an agent tool that reads
> `AGENTS.md` and `.agents/skills`. The conda environment is optional: the
> scripts use only the standard library. On Windows, enable links (Developer
> Mode on) so `.claude/skills` checks out as a link; in an existing checkout, run `git config core.symlinks true`, then
> `rm .claude/skills && git checkout -- .claude/skills`.

Fork the repository on GitHub, then:

```bash
git clone -c core.symlinks=true https://github.com/<your-account>/ntu-ecs-claims-kit.git
cd ntu-ecs-claims-kit
# optional
conda env create -f environment.yml
conda activate ntu-ecs-claims-kit_env_py314
```

There are no build or test commands; the checks under Before You Open a
Pull Request replace them.

## Workflow

1. Create a branch in your fork, named per
   [Conventional Branch](https://conventionalbranch.org/), such as
   `bugfix/receipt-type-rule`.
2. Make one logical change per pull request, and complete the checks below.
3. Open a pull request against `main`. Its title follows the
   [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
   format, `<type>(<scope>): <subject>`. Say what changed and why, and link the
   issue it resolves.
4. The maintainer reviews it and merges it with a merge commit, which uses the
   pull request's title and description. The commits in your branch join `main`
   as they are, so each one follows the same format and holds no real data, not
   even data that a later commit removes.

The workflow is GitHub flow: every change to `main`, the
maintainer's included, goes through a pull request. Force push and history
rewrite on `main` are forbidden; the only exception is removing personal data
published by mistake, which the maintainer approves each time.

## Releases

The maintainer publishes releases when merged changes are worth an update; you
do not need to change a version number or tag anything. While the version is
0.x, a fix raises the last number, and a new capability or a change to the
claim layout or the rules raises the middle one. The
[release notes](https://github.com/luhanghong/ntu-ecs-claims-kit/releases) list
what changed and what a template copy must do to update.

## Change Rules

- **Claims**: follow `.agents/skills/ecs-prepare-claim/SKILL.md`: one
  canonical file per record named `YYYY-MM-DD-Record-ID.ext` in the claim
  root, distinct records never merged, and one `claim-summary.md` per claim.
- **Skills**: state only ECS behavior that was observed, and keep the Hard
  rules and gates. A rule only you want belongs in your own
  `config/local-rules.md`.
- **ECS**: `ECS` is a fixed abbreviation; do not expand or rewrite it.
- **Artifacts**: code, comments, skills, and in-repo docs are English and
  ASCII only. The README and CONTRIBUTING files and their translations are
  the exception (non-English text, and emoji in README files), as
  `AGENTS.md` (Conventions) describes.
- **One source**: edit canonical files only (`AGENTS.md`, `.agents/skills`),
  never an adapter (`CLAUDE.md`, `.claude/skills`).
- **Docs move with the change**: when a change makes a doc inaccurate, fix it
  in the same change set, including `README.md` and every translation in
  `docs/i18n/`.

## AI-Assisted Contributions

You may use AI tools, and you need not say so. You are responsible for the
change as if you had written it yourself: read it, understand it, and check that
it holds no real claim data. Do not list an AI tool as a co-author.

## Before You Open a Pull Request

- [ ] No real receipt, claim summary, or identifier appears in the change or its
      commit messages.
- [ ] After a change to `check_claim.py`, it runs correctly on a made-up claim or on
      one in your private copy.
- [ ] No non-ASCII text outside the README and CONTRIBUTING files:
      `LC_ALL=C git grep -nI --untracked '[^[:print:][:space:]]' -- . ':!README.md' ':!CONTRIBUTING.md' ':!docs/i18n'`
      prints nothing.
- [ ] README and CONTRIBUTING files agree with their translations.
- [ ] The pull request title and every commit message follow Conventional Commits.

## License

Contributions are accepted under the project's [MIT license](LICENSE).
