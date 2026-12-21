---
name: ecs-add-expenses
description: Add and verify receipt-level expense items in the NTU EXPENSE CLAIM SYSTEM, inside a claim the user has created. Use when working in an authenticated NTU ECS claim under Expense items and Add expense to enter one item per receipt from a Claim summary with its attachment, reconcile counts and totals, resume a partial entry, handle a sent-back correction or replaced receipt file, audit a claim, or check and record a submission. Never creates a claim, and never submits one without the user's explicit request naming its Claim ID.
compatibility: Requires an authenticated browser session with access to the NTU EXPENSE CLAIM SYSTEM, permission for that browser to upload local files, git 2.22 or later, Python 3.10 or later for the Claim checker, and the ecs-prepare-claim skill in the same skills directory.
---

# Goal

Enter a prepared Claim into the claim the user created in ECS, one expense item per record with its approved reason, Receipt Type, and canonical attachment; verify what ECS stored; record the outcome in `claim-summary.md`; and carry out sent-back corrections, pending ECS work, audits, and submission checks, without ever creating a claim or submitting one unasked.

# When NOT to use

* Preparing or changing Claim files, reasons, Receipt Types, or the summary structure, or migrating a Claim: `ecs-prepare-claim`.
* No claim exists in ECS yet: the user creates it; this skill never does.
* `## Claim name` still reads `<TODO>`: settle it with `ecs-prepare-claim` first.

# Procedure

Terms such as choice question, independent reads, invoke, and suggest follow AGENTS.md (Skill authoring); in a non-interactive session every gate ends this skill.

This skill depends on `ecs-prepare-claim` (`../ecs-prepare-claim/SKILL.md`), which owns the Claim files, the summary format, the reason and Receipt Type rules, the Claim checker, and the definition of an older-format summary. Do not ask a question the user's request already answers.

Read each reference when its moment comes:

- `references/ecs-pages.md`: before the first action in ECS in a session. Pages, field order, pre-save and post-save checks, submit dialogs, and the submission check.
- `references/existing-items.md`: when the open claim already holds items, or the summary is in an older format, and before any sent-back correction, pending bullet, or audit.
- `references/recording-results.md`: before writing any ECS outcome into `claim-summary.md`.
- `../ecs-prepare-claim/references/record-identification.md`, Receipt Type section: when a summary has no `Receipt Type` column or a Receipt Type is in question.
- `../ecs-prepare-claim/references/summary-format.md`: when a summary section or column is unclear.

Track an entry as a checklist:

1. Identity, source rows, and entry plan (Before any edit).
2. Reason approval.
3. First item, first Save draft, Claim ID.
4. Remaining items, with a Save draft about every 8 items.
5. Final Save draft, fresh load, Verify.
6. Record results; then stop, or submit on an explicit opt-in.

## Gotchas

- **Saving an item does not store it.** An item's `Save` only adds it to the open page. It reaches the server when the claim-level `Save draft` finishes; leaving or reloading the page earlier loses it. A whole long entry has been lost this way.
- **A new claim has no Claim ID** until its first finished Save draft, and ECS refuses a Save draft with no item.
- **The dashboard amount is not proof.** After an interrupted Save draft it showed the full total while the claim held one item. Only the claim page, freshly loaded, shows what is stored.
- **Changing Expense Type resets the form:** it clears the amount and reason and sets Receipt Type back to `Local Receipt (with GST)`. Set it first, and recheck every field after changing it on a saved item.
- **An amount can land wrong.** The field has dropped the cents of an amount that was entered with them. Run the pre-save check on every item.
- **Exchange rates follow the month of the transaction date**, not the entry date: in the rates observed, CNY items dated in the same month shared one rate, and items entered together but dated in different months did not. Record the rate each item shows; never predict it.
- **The delete icon sits next to the edit icon** in every draft row and attachment row.

## Before any edit

1. **Session.** Use the user's authenticated browser session, inside a claim the user has created. When none exists, stop and ask the user to create it, giving the `## Claim name` and `## CC/WBS Charging Account (OOE)` from the summary.
2. **Identity.** Confirm the open ECS claim is the Claim the summary describes. A request naming both the ECS claim (link or Claim ID) and the Claim directory settles this unless a point below conflicts:
   - `## Claim ID` holds an ECS Claim ID (such as `GE00000000`): the open claim must show it; on any other ID, stop and ask.
   - `## Claim ID` holds a non-ECS note (such as `Not in ECS:` or a note that the receipts go to a colleague): stop and ask, since someone else may claim these receipts. When the user decides to enter the Claim here and confirms, replace the note with the ECS Claim ID before the first item (on a new draft, right after its first Save draft), and record the replacement in `## ECS Entry Reconciliation`.
   - `## Claim ID` reads `<TODO>` and the open claim shows a Claim ID: compare its name with `## Claim name`, ask the user to confirm when the names differ or the request did not settle it, and write the ID into the summary before entering anything.
   - The summary records an entry in progress or complete (`## ECS Entry Reconciliation`) and the open claim is a different or empty draft: stop and ask; entering the items again would claim them twice.
   - Otherwise, when the open claim is a new draft (no Claim ID, no items), follow New draft.
3. **Charging account.** Compare the open claim's account with the OOE. Report a mismatch or a `<TODO>` OOE before editing; either blocks any submit. Write the ECS value into the summary only after the user confirms it.
4. **Source rows.** Run the checker from the repository toplevel:

   ```
   python .agents/skills/ecs-prepare-claim/scripts/check_claim.py <Claim directory> --rows-out <temporary directory>/rows.json
   ```

   - Exit 0: `entry_plan` gives the rows and sum per entry currency, and `rows.json` holds each row's date, record ID, file, currency, amount, Receipt Type, and exact reason. Copy values from it; never retype them. It is not written while the reasons are unapproved.
   - Exit 1: enter nothing until the problems are fixed. Handle an approval problem under Reason approval; report any other and suggest `ecs-prepare-claim`.
   - Exit 3 (older format): build the rows as `references/existing-items.md` describes. Without Python, build and check them by hand, choosing the currency from the `Amount Paid SGD` cell, never from the CNY cell.
   - `log_overrides` not empty: ECS holds other values than the rows. For a bullet marked `summary only, not changed in ECS`, use its old value in entry and Verify, and adjust the `entry_plan` sum by the difference.
5. **Existing items.** When the claim already holds items, match them with the source rows as `references/existing-items.md` describes before adding anything. An exact attachment filename is the only proof that a row is entered; date and amount never are. Stop and ask about an item without an attachment unless exactly one unmatched row agrees with it in every field, and about an item whose file belongs to no record.
6. **Entry plan.** Before the first item of an entry, first or resumed, report for the rows still to enter: the rows and sum per currency, each row stating SGD and another currency with its SGD amount (all planned as SGD), and every row with a non-default Expense Type.

### New draft

A new draft opens with an empty name and a default charging account. Ask one choice question showing the current and the intended values: **set the name and charging account, then start the entry**; **set the name only** (the account mismatch then blocks any submit); or **the user fills them in**. Saving a draft the user opened is not creating a claim. Then enter the first item, let its Save draft finish, and write the Claim ID ECS now shows into `## Claim ID`, with the in-progress line, before entering the second item.

## Reason approval

Before typing or saving any reason in ECS, the reasons being typed must be approved. A task that types no reason, such as a Receipt Type or attachment correction, needs no reason approval.

- **Approved.** Cite the approval line in `## Reason Approval` and do not ask again when its Record ID list equals the current rows (the checker compares them) and git shows no change to the reasons, Receipt Types, or Record IDs in Claim Details after the change that wrote the line. Other changes, such as an amount, do not affect it, and a line written in this session after the rows counts as current. When git cannot order the two (both in one uncommitted change, or git does not track the Claim), ask whether the approval still stands.
- **Not approved**, or the line starts with `Pending:`. Output the complete review table (`ecs-prepare-claim`, Reason and Receipt Type approval), ask for one batch confirmation, and stop until the user approves; then write each approved reason and Receipt Type into its row, write the approval line, and rerun the checker.
- **Any reason changes.** Output the revised table and get it approved again. Enter only the confirmed English text. Silence or approval of another action is never approval of the reasons.
- **Older-format summary.** Never add `## Reason Approval`; follow `references/existing-items.md`. Its gates: ask whether a reason shared by several rows changes for all rows, for this item only, or by migrating the Claim; and get the complete Receipt Type list confirmed when the summary has no such column.

## Enter each receipt

Use **Expense items > Add expense** with these values, in the field order `references/ecs-pages.md` gives:

- **Transaction date:** the record's receipt or invoice date.
- **Expense type:** `Other expenses (Non travel related)`. For a passenger ride (Grab, taxi, private hire) use `Public Transport / Taxi / Private Hire - Local`, since a verifier has sent back a ride entered under the default; goods deliveries such as Lalamove keep the default. The user or the document may require another type.
- **Currency and amount:** `SGD` and `Amount Paid SGD` when the record states an SGD amount, even when it also states CNY or another currency: entering the other currency lets ECS convert at its own rate, so the claimed SGD no longer matches the receipt. Otherwise the stated currency (usually `CNY`; any other is handled the same way) and its amount paid. Never type a converted amount. A record that states no SGD may be entered in SGD only when a document states the SGD actually paid, such as a card statement, and only after `ecs-prepare-claim` has recorded that amount in its row and in `## Payment Notes`.
- **Reason for expense:** the approved English reason, 255 characters or fewer, never truncated by the page.
- **Receipt type:** the row's `Receipt Type`.
- **No Receipt items:** select `No Receipt` and enter the `Justification For No Receipt`, drafted from the record's `## Payment Notes` bullet under the character rules in `references/ecs-pages.md`. Save it only after the user confirms the exact text; when ECS rejects it, rewrite it with the same meaning and confirm again.
- **Attachment:** exactly one file, the record's canonical file, unless the user or the summary specifies another grouping. Attachment type is `Receipt`, or `Supporting documents` for a No Receipt item.

Run the pre-save check before every item's `Save` and the post-save check after it. Fix a failed field and check again; after three failed tries, stop. Identify an item by its canonical filename, never by a position in a list or by record ID alone: `NO-ID-NN` restarts on each date.

- Before the first item is saved, a Receipt Type, currency, or grouping the user wants changed is a Claim Details change: have `ecs-prepare-claim` record it and reset the approval, then continue. After it, a Receipt Type change the user confirms is made in ECS and recorded under Record results; it does not reset the approval.
- When a required field or amount is ambiguous, stop before saving that item and ask.
- When the browser blocks file selection, ask the user to allow the agent's browser to access local files, then resume the unfinished item.

### Save draft checkpoints

Save draft after the first item, then about every 8 items, and after the last one:

1. Click `Save draft` and leave the page alone until the loading overlay has gone; it takes longer as items accumulate.
2. Confirm the item count and `Total expenses` equal those before the click.
3. After the first and the last checkpoint, load the claim in a second tab and confirm the same count and total there. Never reload the entry tab to check.
4. Update the in-progress line, which counts only items covered by a finished Save draft.

Before stopping or waiting for the user in the middle of an entry, close the unfinished item form with its `Cancel` and finish a Save draft, so that no completed item exists only in the page.

When the page was lost, what a fresh load shows is the truth: correct the in-progress line, match the items again (Before any edit, step 5), and enter only the unmatched rows.

## Sent-back corrections, pending ECS work, and audits

Follow `references/existing-items.md`. These rules always hold:

- Every edit ends with a finished Save draft and a fresh load that shows the new values.
- Ask the user before removing a superseded attachment.
- An audit never adds, attaches, edits, or saves anything in ECS. Read submitted items with View. A draft offers only the edit form: open it, read it, and close it with the form's own `Cancel`, not the claim-level one.
- A correction an audit reveals runs afterwards as a separate correction task.

## Verify

After the final Save draft, load the claim fresh, open every item, and compare it with its source row, matched by attachment filename. One complete pass is enough. After a later edit, recheck the edited items, the counts, and the totals; repeat the full pass only when the user asks.

1. Each item carries its record's canonical filename, date, Expense Type, currency, amount, exact approved reason, Receipt Type, and Attachment type. A No Receipt item's justification matches the confirmed text. A ride saved under the default Expense Type before this rule applied is a note, not a gap.
2. The summary record count, the canonical file count, and the ECS item count are equal, allowing for pre-existing unrelated items. Every item has exactly one attachment unless another grouping was specified or the user chose to keep a superseded file.
3. Per entry currency, the items sum to the checker's `entry_plan`, or to the hand-built rows when the checker cannot read the summary. Never take expected sums from ECS's displayed amounts, which match ECS's own total whatever currency was chosen, or from the Claim Totals CNY figure, which also counts the CNY side of records entered in SGD.
4. ECS `Total expenses` and `Total Reimbursable Amount` equal the sum of the displayed SGD amounts.
5. The claim name and charging account match the summary, and no item shows a policy violation.
6. When ECS warns about or flags duplicates, compare them with the checker's `same_date_and_amount` pairs, confirm each item has its own filename and record ID, and record the pairs as the probable cause; when no `Is duplicated?` cell is set, say that ECS named no item. Report a flagged item this does not explain, and any possible double payment (`ecs-prepare-claim`, Receipt workflow step 2) whose decision `## Payment Notes` does not record, apart from pairs settled by the local rules defined there.

Report counts, totals per currency, ECS-converted SGD totals, exceptions, and the limit of the check: it compares ECS with the summary, not the summary with the receipts.

## Record results in the Claim Summary

Write ECS outcomes as `references/recording-results.md` defines: `## ECS Entry Reconciliation` for an entry, and one dated bullet in `## ECS Modification Log` for every correction, later edit, audit, or submission. Earlier sections change only as that file allows.

## Submission boundary

Saving items and drafts is part of the entry; submitting is not. Treat a submission as final: the submitted claim shows `Recall`, but its effect is unverified, so never present it as an undo.

- **The agent submits** only after every Verify step has passed and an explicit in-turn opt-in (AGENTS.md, Skill authoring) names the submit action, this Claim ID, and the DOA approver, for example `yes, submit GE00000000 to <DOA approver>`. Offer the approver of the latest recorded submission, or ask. A general approval such as "looks good", "submit it", or "finish it" is not an opt-in; answer it with a choice question between **stop here, unsubmitted** and that option. The declaration ECS then shows is made in the user's name: quote it in full and accept it only after the user agrees to it. Stop and ask the same way about anything else a dialog requests.
- **The user submits:** when they say so, do not submit anything; go straight to the submission check. When ECS still shows a draft, report that and record nothing.
- **After either,** run the submission check in `references/ecs-pages.md` and record it.

# Hard rules

* NEVER create a claim in ECS.
* NEVER click `Submit` unless every Verify step has passed and the user gave the opt-in described under Submission boundary, and never click `Recall` or the claim-level `Delete` without an explicit request naming it and the Claim ID.
* NEVER reload, leave, or close the entry page while a Save draft is running or items are unsaved, and never report an item as saved before its Save draft has finished.
* NEVER edit a claim that fails the identity checks under Before any edit, or a Claim whose `## Claim ID` holds a non-ECS note, without the user's decision.
* NEVER add an item for a record already matched or pending, and never add, attach, edit, or save anything during an audit.
* NEVER enter a record that states an SGD amount in any other currency.
* NEVER type a converted amount, a reason the user has not approved, or a justification the user has not confirmed.
* NEVER delete items or attachments, save unrelated edits, or alter approval data without explicit authorization.
* NEVER edit or remove an earlier `## ECS Modification Log` bullet.
