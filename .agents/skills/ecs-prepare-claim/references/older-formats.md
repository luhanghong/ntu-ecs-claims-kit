# Older-format Claims and migration

Loaded from `ecs-prepare-claim/SKILL.md`. Read this file before changing or migrating a Claim whose summary is in an older format (Changing an existing Claim). The questions listed there and the Hard rules in `SKILL.md` remain in force throughout.

## Changing an older-format Claim

Change only the rows, files, and sections the request needs, in the summary's existing structure and order; add no new section or column, except `## ECS Modification Log` at the end of the summary when a bullet under Changing an existing Claim needs it. The per-row reason, approval line, `Receipt Type`, `Related IDs`, section-order, and file-count rules apply only after migration. An older-format Claim can still have per-row reasons.

- A reason edit changes the reason where it lives: a `Reason for expense` cell, or a claim-level `## Reason for expense` section. When that section is shared by several rows and the request does not say which, ask whether to change it for all rows, change only this row, or migrate the Claim. Changing only this row leaves the shared section unchanged and records the row's new reason in the `## ECS Modification Log` bullet described under Changing an existing Claim.
- Review only the affected reasons in the review table, approved in the session.

## Migration

Migration happens only when the user asks for that Claim by name. Build and hash-check the canonical files first, update `claim-summary.md`, and only then remove duplicate copies and obsolete directories. Rerun the step 1 and step 2 records for the migrated rows (Related IDs, the notes local rules require). For a Claim already in ECS, keep what ECS holds and do not ask whether the change is summary only:

- Each row's reason starts as the reason ECS received (the claim-level reason copied to each row, or the new value of a `pending ECS update` bullet marked done), marked `kept from ECS` in the fallback column and exempt from the receipt-specific reason preference and checklist item. For a row whose reason was changed summary only, ask which reason to keep. For a row with an open `pending ECS update` or `pending ECS upload` bullet, ask whether to finish that ECS work first (suggest `ecs-add-expenses`) or keep ECS's old value.
- Receipt Types come from the user, or from a read-only audit by `ecs-add-expenses`.
- The migrated rows get the normal review table and approval line, and a dated `## ECS Modification Log` bullet `migrated, not changed in ECS`.
