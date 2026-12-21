# Local rules (example)

Copy this file to `config/local-rules.md`, then keep, change, or add rules in
plain language. `ecs-prepare-claim` reads that file, never this example, before
it identifies receipts. A rule can settle a question the skill would otherwise
ask; it cannot override the skill's Hard rules.

- **Separate charges.** Merchant A bills goods and installation on two receipts
  of the same amount. They are separate payments: claim both, do not ask, and
  name both receipts in one `## Payment Notes` bullet.
- **Gloss.** In every reason review table, include the gloss column in French.
