# Items already in ECS: resuming, corrections, and audits

Loaded from `ecs-add-expenses/SKILL.md`. Read this file when the open claim already holds items or the summary is in an older format, and before any sent-back correction, pending bullet, or audit. The rules and Hard rules in `SKILL.md` remain in force throughout.

## Contents

- Matching items with source rows
- Older-format summaries
- Sent-back corrections
- Pending ECS work
- Audits

## Matching items with source rows

The draft grid shows no filenames, so open each existing item to read its attachment, and close it with the form's own `Cancel`:

- A source row is entered when an ECS item carries its exact attachment filename. Several receipts can share a date and amount, so date and amount alone never prove a row is entered.
- A record with an open `pending ECS update` or `pending ECS upload` bullet in `## ECS Modification Log` is matched to its existing item (by its old filename) and updated there under Pending ECS work, never added again. A pending bullet is open until a later dated bullet contains `done:` followed by the same pending text.
- An ECS item with no attachment is an incomplete entry. Compare it only with source rows not already matched, by date and by the amount in the currency it was entered in (the original amount for a CNY-entered item, not the SGD amount ECS derived). When exactly one source row matches, reopen the item and check its currency, amount, reason, and Receipt Type; if all agree, attach the canonical file and save it instead of adding a row. On any difference, or when none or several match, stop and ask.
- An ECS item whose attachment filename matches no canonical file, and no superseded name in `## ECS Modification Log`, is unexplained: stop and ask.
- Then enter every still-unmatched source row in Claim order (Claim Details row order). Never rely on the position of the last saved item, and never duplicate a row. During an audit, report unmatched rows instead of entering them.

## Older-format summaries

A summary is in an older format when it lacks `## Reason Approval` or the `Receipt Type` column (the checker exits 3).

- **Source rows.** Build them by hand. The reason comes from the record's `Reason for expense` cell, or from the claim-level `## Reason for expense` section; the latest `## ECS Modification Log` bullet that gives a new value for a record overrides it. For a bullet marked `summary only, not changed in ECS`, use its old value, since the summary already shows the new one. Choose the entry currency from the SGD amount paid, never from the CNY amount.
- **Reason approval.** Review in the session only the reasons this task types or changes. Record the approval in `## ECS Entry Reconciliation` during an entry, or in the task's `## ECS Modification Log` bullet during a correction or edit. A reason carried by a `pending ECS update` bullet that records its approval needs no new approval.
- **Shared claim-level reason.** When the reason to change is shared by several rows and the request does not say which, ask whether to change it for all rows, change only this item, or migrate the Claim (migration belongs to `ecs-prepare-claim`). Changing only this item leaves the shared section unchanged and records the item's new reason in the `## ECS Modification Log` bullet.
- **Receipt Types.** Without a `Receipt Type` column, set each type with the `ecs-prepare-claim` Receipt Type rule (linked from `SKILL.md`), and get the complete per-record list confirmed before the first entry.

## Sent-back corrections

- Read the item's `Send back history` and the claim comments first, and show the user both with the proposed change.
- In a sent-back claim only the returned item may show Edit; read the others with View, and do not treat their read-only state as an error.
- **Receipt Type** on the item and **Attachment type** on each file are separate fields; changing one never changes the other. Changing Expense Type clears the amount and reason and resets Receipt Type, so enter all three again.
- A change to `No Receipt` needs a user-confirmed `Justification For No Receipt`, and a file kept as evidence rather than a receipt gets Attachment type `Supporting documents`.
- Save an edited attachment in its sub-form first, then the item, then Save draft. After a fresh load, reopen the item and confirm every field, the attachment filename, and the Attachment type; never infer success from clicking Save. Saving attachment metadata can refresh its Uploaded date; note that when reporting.
- Resubmitting is a submission: it needs its own opt-in. When a claim comment should answer the verifier, draft it and type it only after the user approves the text.

## Pending ECS work

- For each open `pending ECS update` bullet, make that change in the record's existing item, confirm it as above, and append the task's dated Modification Log bullet in the form `YYYY-MM-DD: done: <the pending text>; <details>`.
- For each open `pending ECS upload` bullet, upload the new file to the record's item, confirm it appears with the right Attachment type, ask the user before removing the superseded attachment, and append the bullet in the same form, stating whether the old file was removed or kept.

## Audits

1. Run the checker again on the current summary; never reuse rows from an earlier task.
2. Load the claim fresh, read every item (View when submitted, the edit form closed with its own `Cancel` in a draft), and compare it with its source row as Verify lists.
3. In an older summary without a `Receipt Type` column, derive each expected type as above and report it as unconfirmed.
4. Report every gap, and what the audit did not cover: it compares filenames and displayed sizes, not file contents, and it does not compare the summary with the receipts.
5. Record the audit only as one `## ECS Modification Log` bullet; when the summary has no `Receipt Type` column, that bullet lists each item's saved Receipt Type.
