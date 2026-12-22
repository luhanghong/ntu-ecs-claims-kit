# Security Policy

## Supported Versions

Fixes land on `main` and ship in the next release. Older releases get no
separate fixes.

| Version | Supported |
|---|---|
| Latest release and `main` | Yes |
| Older releases | No |

## Reporting a Vulnerability

Please do not describe security or privacy problems in issues, discussions,
or pull requests.

Report them privately with GitHub's
[private vulnerability reporting](https://github.com/luhanghong/ntu-ecs-claims-kit/security/advisories/new).

Include what you can of:

- the affected file or skill, and the release or commit you saw it in;
- steps to reproduce, and the agent tool and shell used;
- the impact, and a suggested fix if you have one.

## What to Expect

- An acknowledgement in the private report. This is a single-maintainer
  project, so responses are best effort.
- Updates in the same report as the problem is fixed.
- Coordinated disclosure once a fix is released, with credit to you unless you
  prefer otherwise.
- A fix on `main`. Personal data published by mistake is also
  removed from the history. Copies others have already made cannot be recalled.

If you exposed your own receipts in a fork or pull request, delete the fork or
branch at once and report it here: a pull request keeps its commits even after
the branch is gone, and only GitHub Support can remove them.

## Scope

In scope: real personal or financial data published in this repository, and
anything in the skills that could expose a user's receipts or make an agent
submit a claim, delete ECS rows, or alter approval data without the user's
explicit request.

Out of scope: vulnerabilities in NTU EXPENSE CLAIM SYSTEM (ECS) itself, in
GitHub, or in third-party software the skills call (git, agent tools,
browsers); report those to their owners.
