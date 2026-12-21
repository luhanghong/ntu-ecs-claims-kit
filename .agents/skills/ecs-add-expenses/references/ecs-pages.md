# ECS pages and field behavior

Loaded from `ecs-add-expenses/SKILL.md`. Read this file before the first action in ECS in a session. It describes what the pages did when last used; when a page differs, trust the page, look before clicking, and report the difference. The Gotchas and Hard rules in `SKILL.md` remain in force throughout.

## Contents

- Pages
- Charging account
- Add Expense form: field order
- Pre-save and post-save checks
- Scripting the entry
- No Receipt justification
- Submit dialogs
- Submission check

## Pages

| Page | Shows | Use it for |
|---|---|---|
| Expense Claim Dashboard | every claim with Claim ID, status, and amount | finding a Claim ID and its status, never as proof of stored items |
| Create General Expense Claim (draft) | claim fields, expense grid, charging account, comments, claim-level attachments; `Submit`, `Save draft`, `Delete`, `Cancel` | entry and draft audits |
| Review page (submitted) | workflow and the same data read-only, with a View icon per item; `Recall`, `Copy to new claim`, `Close` | submission checks and later audits |

- The draft grid scrolls sideways: `Is duplicated?`, `Send back history`, and the row icons (edit, then delete) are at the right end. It has listed more than 70 items on one page, and it shows no filenames.
- The claim-level Attachment section is not for receipts; each receipt goes into its item.

## Charging account

The account fields fill in a few seconds after the page appears; wait for them before comparing. To change the account, set `CC/WBS` first (`WBS` for a WBS code), which empties `CC/WBS Charging Account`; then open that list and choose the entry whose code equals the OOE exactly.

## Add Expense form: field order

1. `Transaction Date`.
2. `Expense Type`. Wait about 2 seconds for the form to refresh. ECS prints an en dash in the ride option, `Public Transport / Taxi / Private Hire - Local`.
3. `Currency`, when it is not SGD. Wait until `Exchange Rate` changes from `1.00000`.
4. `Amount`. Enter it as real input, then leave the field. A value assigned by script without input events leaves `Amount (SGD)` at `0.00`.
5. `Reason For Expense`.
6. Receipt Type. It starts at `Local Receipt (with GST)`.
7. `Add receipt/attachment`. The document type starts at `Receipt`. Choose the file and wait until its name appears; the dialog then shrinks and its `Save` button moves, so locate the button again before clicking. The file must appear in the item's attachment table.

ECS accepts PNG, JPEG, and PDF, up to 7 files and 7 MB in total per item.

## Pre-save and post-save checks

Pre-save, read back from the form and compare with the source row:

- [ ] date, Expense Type, currency
- [ ] amount, to the cent
- [ ] `Amount (SGD)`: equal to the amount for an SGD item, otherwise the amount times the displayed rate, to the cent
- [ ] reason, character for character
- [ ] Receipt Type
- [ ] exactly one attachment, with the record's canonical filename and the right type

Post-save: the form has closed. For a new item, the grid has one more row and `Total expenses` rose by exactly its `Amount (SGD)`. For an edited item, the row count is unchanged and the total moved only by the difference in its amount.

Keep the displayed rate and SGD amount of every item not entered in SGD for the reconciliation table.

## Scripting the entry

A Claim of more than a few records is faster and safer to enter when the agent can script the page. Any such script:

- reads values from `rows.json` and identifies every item by its canonical filename;
- runs both checks on every item, and stops without saving when the pre-save check still fails;
- waits for a condition (a field value, a closed dialog, a cleared overlay), not only a fixed time;
- refuses a filename it has already saved;
- never touches `Submit`, `Recall`, the claim-level `Delete`, or a delete icon.

Enter the first item, and the first item in each other currency, step by step with a look at the page before running the rest. Never commit the script: it depends on page internals that change.

## No Receipt justification

ECS accepts only plain English letters, digits, and spaces. Write amounts without decimals or symbols (`SGD 5`, not `S$5.00`; cents as `SGD 5 and 50 cents`), use no commas or final period, and never use `NIL`, `NA`, `NULL`, or `N/A`.

## Submit dialogs

`Submit` has led to two dialogs:

1. `Select a DOA`: the DOA approver, taken from the user's opt-in.
2. `Acknowledgement Required`: a research-purpose declaration made in the user's name; quote it and wait for the user's agreement.

## Submission check

Read only, on the dashboard and the review page:

- [ ] status (for example `Pending Verifier`) and the `Submitted on ...` comment with its time
- [ ] workflow steps and the DOA approver
- [ ] item count, `Total expenses`, and `Total Reimbursable Amount` equal to the verified draft
- [ ] claim name and charging account
- [ ] `Policy violation` and `Is duplicated?`; ECS has set the duplicate flag only after a submission

Open every item with View only when the draft had no complete Verify after its last edit, or when the user asks.
