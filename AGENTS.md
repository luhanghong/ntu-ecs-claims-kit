# Agent Instructions

Instructions for every AI agent tool working in this repository. This file is
the single source of instructions; a tool-specific file such as `CLAUDE.md`
only imports it.

## Project

ntu-ecs-claims-kit: a public workspace kit for preparing NTU EXPENSE CLAIM
SYSTEM (ECS) claims and entering them into ECS with an agent. It is an
unofficial project, not affiliated with NTU. It holds the skills, the claim
layout, and the conventions, and never a real claim.

A user works in a private copy: each `claims/YYYY-MM-DD/` directory, named by
its claim date, holds one claim's canonical receipt files plus its
`claim-summary.md`, `_inbox/` stages raw receipts, and the optional
`config/local-rules.md` holds the user's standing decisions. The
`.gitignore` in each of the three directories keeps them untracked here.

## Commands

No build or test commands. Python tooling runs in the conda env defined by
the root `environment.yml` (`conda env create -f environment.yml`, then
`conda activate ntu-ecs-claims-kit_env_py314`). Check a claim's files
and summary, read-only, with
`python .agents/skills/ecs-prepare-claim/scripts/check_claim.py <claim-dir>`
(standard library only, so any Python 3.10 or later runs it). Claims are
handled through the project skills:

- `ecs-prepare-claim`: identify and rename receipts from `_inbox/`, move them
  into the claim directory, and update `claim-summary.md`.
- `ecs-add-expenses`: enter a prepared claim into ECS from an authenticated
  browser session, inside a claim the user has created, and reconcile counts
  and totals; it also handles sent-back corrections, replaced receipt files,
  audits, and submission checks in ECS.

## Conventions

- **No real data.** In this public repository and its forks, never commit a
  receipt, a claim summary, or an identifier taken from one (claim ID, invoice,
  order, booking, card, or account number, personal name) in a file, an
  example, or a commit message. Examples use made-up values such as
  `GE00000000`. A private copy whose user has deleted `claims/.gitignore` does
  track its own claims.
- A rule that only one user wants belongs in that user's
  `config/local-rules.md`, not in a skill.
- `ECS` is a fixed abbreviation; do not expand or rewrite it. The claim
  layout and naming rules live in
  `.agents/skills/ecs-prepare-claim/SKILL.md`.
- GitHub flow: every change to `main`, the maintainer's included, goes through
  a pull request, which is merged with a merge commit. Its title becomes that
  commit's subject and its description the body, and the branch's own commits
  join `main` as they are, so all of them follow the commit format. Release tags
  sit on the merge commit. Never force-push or rewrite `main`, except to
  remove personal data published by mistake, with the maintainer's approval
  each time.
- Commit messages follow
  [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), and
  branch names follow [Conventional Branch](https://conventionalbranch.org/).
- `README.md` and `CONTRIBUTING.md` are canonical English; each translation
  in `docs/i18n/<NAME>.<locale>.md` changes in the same change set. The
  front-page documents, their translations, the header images in
  `.github/assets/`, and `.github/settings.yml` change together. README
  files may use emoji; README and CONTRIBUTING files and their translations
  may use non-English text; code, comments, skills, and other in-repo docs
  are English and ASCII only.
- `.github/settings.yml` (the GitHub About panel) is a record GitHub does
  not read: change the file first, then apply it on GitHub by hand; copy a
  change made on GitHub back into the file. The same holds for the rulesets
  that protect `main` and the release tags, in `.github/rulesets/<name>.json`.
- When a change makes a doc inaccurate, fix the doc in the same change set.

## Layout

- `AGENTS.md` (this file): instructions. Tools that do not read it get a
  thin adapter that imports it, never a copy; `CLAUDE.md` holds only the
  `@AGENTS.md` import.
- `.agents/skills/<name>/SKILL.md`: the project skills (`ecs-*`). A tool that reads skills only from its own directory gets a relative
  link, `.<tool>/skills -> ../.agents/skills`; `.claude/skills` is that
  link for Claude Code.
- `config/`: the user's settings. `local-rules.example.md` shows the format of
  `local-rules.md`, which `ecs-prepare-claim` reads when it exists.
- On Windows, links need Developer Mode or administrator rights plus
  `git config core.symlinks true`; to repair a link checked out as a plain
  file, run `rm <link> && git checkout -- <link>`.

## Skill authoring

Project skills must run under any agent tool, so they follow these rules:

- Frontmatter requires `name` and `description`; the only optional field
  allowed is `compatibility`, for environment needs such as network access
  or an installed program. Frontmatter must be valid YAML: quote a value,
  or use a block scalar such as `>-`, when it contains `: `.
- Size follows the Agent Skills specification: `name` at most 64
  characters, `description` at most 1024 characters and about 100 tokens,
  `compatibility` at most 500 characters, and SKILL.md under 500 lines
  with a body under 4500 tokens. Move detail an agent needs only at one
  step into `references/` and templates into `assets/`, and name the file at
  that step; gates, gotchas, and Hard rules stay in SKILL.md. Link every
  reference directly from SKILL.md, and open one longer than 100 lines with
  a contents list.
- Deterministic checks go into `scripts/`: Python standard library only,
  never interactive, with `--help`, JSON on stdout, diagnostics on stderr,
  and documented exit codes. Never commit a script that drives ECS pages;
  describe the page behavior in a reference instead.
- Keep a file two skills use in the skill that owns its subject, never as a
  copy. File dependencies run one way (`ecs-add-expenses` uses
  `ecs-prepare-claim`); the using skill names the other in `compatibility`
  and links each shared file from its own SKILL.md.
- When a run hits an ECS behavior the skill gets wrong, correct the skill in
  its Gotchas or page reference, stating only what was observed.
- Every SKILL.md begins its Procedure with this line: "Terms such as choice
  question, independent reads, invoke, and suggest follow AGENTS.md (Skill
  authoring); in a non-interactive session every gate ends this skill."
- Name capabilities, never a specific tool's feature or tool names. Each tool
  maps these terms to its own features:
  - **gate**: a step whose action waits on the user: a choice question used
    as a gate, a confirmation, or an explicit in-turn opt-in.
  - **choice question**: 2 to 4 options, mutually exclusive unless the
    question is multi-select, each with its tradeoff; the user may always
    answer in their own words. Use the tool's structured question interface
    when it has one, otherwise numbered options in plain text, then wait. A
    choice question used as a gate blocks the gated action until the user
    answers.
  - **explicit in-turn opt-in**: a reply in the current turn that names the
    protected action and its target, either typed or by choosing an option
    whose label states that action and target (for example `yes, submit
    GE00000000`). A generic yes, or approval from an earlier turn, is not an
    opt-in.
  - **non-interactive session**: when the session cannot put a question to
    the user and receive the answer (batch, CI, or cloud runs), every gate
    ends the skill: stop, report the pending question and the current state,
    and take no gated action. Never pick an option on the user's behalf; an
    explicit in-turn opt-in can only come from the user.
  - **independent reads**: reads that do not depend on each other; run them
    concurrently when the agent can, otherwise one after another in any
    order.
  - **in-place edit** / **write the file**: change part of a file while
    preserving the rest, versus create or replace a whole file.
  - **the agent**: whichever tool is executing the skill.
  - **skill directory** (`<skill-dir>`): the absolute path of the directory
    holding the running skill's SKILL.md. Paths such as `references/x.md` in
    a skill resolve against it. When the tool does not show it, use
    `<repository toplevel>/.agents/skills/<name>`.
  - **invoke `<skill>`**: the agent runs that skill now, under that skill's
    own gates, however the tool triggers skills.
  - **suggest `<skill>`**: name that skill to the user as a next step without
    running it.
