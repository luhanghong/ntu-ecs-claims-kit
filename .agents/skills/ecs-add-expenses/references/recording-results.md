# Recording ECS results in claim-summary.md

Loaded from `ecs-add-expenses/SKILL.md`. Read this file before writing any ECS outcome. The Hard rules in `SKILL.md` remain in force throughout.

Write ECS outcomes after `## Check Total`: `## ECS Entry Reconciliation` first, then `## ECS Modification Log`. In an older summary where these sections already sit elsewhere, update them in place and keep its order.

## Changes to earlier sections

Earlier sections change only as follows:

- `## Claim ID`: fill `<TODO>` with the ECS Claim ID, or replace a non-ECS note, as described under Before any edit.
- `## CC/WBS Charging Account (OOE)`: only with the user's confirmation.
- `## Reason Approval` and reason text: as described under Reason approval.
- For a user-confirmed Receipt Type correction after the first entry: update whichever of the record's `Receipt Type` cell and `## Payment Notes` bullet exist (adding the fact the correction rests on), and record the rest in the Modification Log bullet; add no new cell or section, except that a correction to `No Receipt` adds the record's `## Payment Notes` bullet (and the section when absent), which the justification is drafted from. When an approval line exists, keep it and append `; <Record ID> Receipt Type corrected to <type> on YYYY-MM-DD, confirmed by the user`.

## ECS Entry Reconciliation

Written by an entry (a first entry or a resumed one), never by a correction, an audit, or a submission. While an entry is unfinished the section starts with this line, which counts only items covered by a finished Save draft:

`Entry in progress: <n> of <N> items saved on YYYY-MM-DD`

The finished entry replaces that line and follows this template:

```markdown
## ECS Entry Reconciliation

Entry completed on YYYY-MM-DD; the Claim remains unsubmitted.

- ECS Claim ID: <Claim ID>
- Items saved: <N>
- Attachments saved: <N>
- <claim name or charging account set in ECS, with the old value and the user's approval>

| Record ID | Amount CNY | ECS Exchange Rate | ECS Amount SGD |
|---|---:|---:|---:|
| <each item not entered in SGD, as ECS displayed it> | <amount> | <rate> | <amount> |

- Source total entered in SGD: SGD <sum> (<n> items)
- Source total entered in CNY: CNY <sum> (<n> items)
- ECS-converted SGD total for CNY-entered items: SGD <sum>
- ECS Total expenses: SGD <sum>
- ECS Total Reimbursable Amount: SGD <sum>
- <each ECS warning or flag with its probable cause, or that there was none>
- <how the saved items were verified>
- The Claim was saved as a draft and was not submitted.
```

Omit the table and the CNY lines when every item was entered in SGD. For another currency, name its code in the amount column and totals, such as `Amount USD`. Add when they apply:

- any reason or Receipt Type approval made in the session for an older-format summary, and the Receipt Type of each item that is not `Local Receipt (with GST)` when the summary has no `Receipt Type` column;
- each Expense Type other than `Other expenses (Non travel related)`, with its record;
- the exact justification saved for each No Receipt item;
- a non-ECS `## Claim ID` note that was replaced, with its old text and the user's decision;
- any other exception noted during the entry.

## ECS Modification Log

Append one dated bullet per sent-back correction, later edit, audit, or submission, creating the section when absent. Never edit or remove earlier bullets, and leave `## ECS Entry Reconciliation` as the record of the draft.

- **Correction or edit:** the Claim ID, the record, each field changed with its old and new values, any reason approval made, how the stored result was verified, and that the Claim was not submitted.
- **Audit:** the Claim ID, what was compared, the totals, every gap or that there was none, and that nothing was changed in ECS.
- **Submission:** the Claim ID, who submitted, the opt-in text when the agent did, the `Submitted on ...` comment, the status, the workflow and DOA approver, and the results of the submission check.
