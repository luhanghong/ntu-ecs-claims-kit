---
name: ecs-prepare-claim
description: Prepare or update an ECS Claim's receipt files and claim-summary.md from mixed receipts, invoices, order screenshots, and HEIC/JPEG/PNG/PDF files. Use when creating a Claim under claims/YYYY-MM-DD, identifying receipt dates, record IDs, and Receipt Types, filing one canonical file per receipt named YYYY-MM-DD-Record-ID, or writing the Claim summary. Never merges distinct receipts or creates source/submission copies or date-level summaries; work inside ECS belongs to ecs-add-expenses. ECS is a fixed abbreviation.
compatibility: Requires git 2.22 or later, the ability to read PDF and image receipts including their text layer, a way to convert HEIC images to PDF, JPEG, or PNG, and Python 3.10 or later for the Claim checker.
---

# Goal

Turn raw receipts into a Claim directory `claims/YYYY-MM-DD/` that holds one canonical, submit-ready file per record and one `claim-summary.md` whose reasons and Receipt Types the user has approved, ready for `ecs-add-expenses` to enter into ECS, and keep existing Claims correct when their files or summaries change.

# When NOT to use

* Anything done in ECS (entering items, sent-back corrections, re-uploading a replaced file, audits): `ecs-add-expenses`. When a request needs both, finish the file and summary part here, then invoke or suggest `ecs-add-expenses` as described under Changing an existing Claim.
* Reading or reporting on earlier Claims without changing them: read their files directly.

# Procedure

Terms such as choice question, independent reads, invoke, and suggest follow AGENTS.md (Skill authoring); in a non-interactive session every gate ends this skill.

## Scope

- This skill changes Claim files and `claim-summary.md` only.
- Work from the repository toplevel (`git rev-parse --show-toplevel`), or a project root the user names.
- Git normally ignores `claims/`, `_inbox/`, and `config/local-rules.md`, and many search and listing tools skip ignored files without saying so. List and search with ignored files included, and before relying on a search that found nothing, confirm that it finds an ID you know is there.
- **Local rules.** When `config/local-rules.md` exists, read it before step 1. It holds the user's standing decisions, such as charges that match in amount but are always separate payments. It can settle a question this skill would otherwise ask, but never overrides a Hard rule.
- Do not ask a question the user's request already answers.
- Read each reference at the step that names it: `references/record-identification.md` (step 1), `references/summary-format.md` (Claim summary), and `references/older-formats.md` (Changing an existing Claim). `scripts/check_claim.py` checks a written summary (Verification).

## Claim layout

- A Claim is a directory `claims/YYYY-MM-DD/` named by its Claim date: the date the Claim is prepared, on or after its latest receipt date, unless the user gives another date.
- When any receipt date falls after today, stop and ask before naming the Claim: it may be a misread date or a day and month swap.
- Start a new Claim by creating `claims/YYYY-MM-DD/` and copying the template `assets/claim-summary.md` (in the skill directory) into it; never edit the template while preparing a Claim. When that directory already exists, never copy over it: ask whether to update that Claim or use another date, such as the next unused one. The name never takes a suffix.
- Keep every canonical receipt directly in the Claim root, next to `claim-summary.md`, named `YYYY-MM-DD-Record-ID.ext`.
- Raw inputs arrive in `_inbox/` unless the user names other files. `_inbox/` is a staging area: every input leaves it once filed, and `_inbox/.gitignore`, which keeps the inputs untracked, stays.
- Every other Claim directory is a record: change it only as described under Changing an existing Claim.

## Receipt workflow

### Step 1: identify each record

Read `references/record-identification.md` before identifying any input: it holds the record-ID rules, the date and glyph reading rules, the Receipt Type rule, and the Related IDs rule. Settle each input's receipt date, record ID, Receipt Type, and Related IDs from it. Ask the user, and leave the input in `_inbox/` until answered, when:

- a record ID is partly visible or cut off (never a no-ID record), or several IDs are printed and neither a rule nor an earlier Claim for the same merchant selects one;
- a glyph or a date stays ambiguous after the checks that file gives;
- the document does not settle the Receipt Type.

### Step 2: duplicates and related documents

- **Exact duplicates.** When the same date and record ID appear more than once, compare hashes and content. Keep one file for an exact duplicate, remove the other copy from `_inbox/`, and report it. Append `-02`, `-03`, and so on, in the Record ID and the filename, only for genuinely distinct records.
- **No-ID records.** Number `NO-ID-NN` per date across all Claims, so every no-ID filename is unique in the repository. Before numbering, compare each no-ID input with every other no-ID input and every record of the same date and amount in this Claim and its inputs (a PayNow alert can pay for a ride that also has an e-receipt), and ask when two may be the same payment.
- **Possible double payment.** Two records form a possible double payment when both hold:
  - they share the currency they were paid in and the amount paid in it, to the cent; and
  - both documents charge a non-zero shipping, freight, or delivery amount (only these kinds; rides and other transport do not count), or they share an order or shipment number.

  Ask the user whether each such pair is one payment or two before filing both. When it is one payment, file only the document the user chooses, and leave the other in `_inbox/` and report it. Record every decision in `## Payment Notes`.
- **Settled by local rules.** Do not ask about a pair of records that local rules declare to be separate charges; file both, and add the `## Payment Notes` bullet those rules require.
- **Already claimed.** Search every other directory under `claims/` (filenames, the full text of its `claim-summary.md`, and the text layer of its receipt files) read-only:
  - Blocking match: the record ID; for an older summary, the value in its own `Order ID`, `Invoice No.`, `Slip No.`, or `Receipt No.` column; for a no-ID record, the same date and amount. Set that input aside in `_inbox/`, continue with the others, and before writing the summary report the earlier Claim; file the input only if the user confirms it is a different record.
  - Possible sibling: a Related ID found in another Claim. One order can produce several invoices, so a shared order number alone proves nothing; compare the invoice number, amount, and charge, and ask only when the two could be the same payment.
  - Match an ID of 8 or more characters as a substring, since an earlier file may carry extra characters, and match a shorter ID only as a whole token; compare every hit by hand before acting on it.
  - Never search merchant-wide values printed on every document from a merchant or card: GST registration numbers, voucher codes, bank account details, and card application IDs. Card terminal, approval, and RRN numbers (`TID`, `APPR`, `RRN`) are neither searched nor recorded as Related IDs.
  - Report receipt files without a text layer (image-only PDFs, JPEG, PNG) as not text-searched.

### Step 3: build and file canonical files

- One invoice, order, or receipt is one record; never merge distinct records. When one record's pages arrive as separate files, combine them in page order into one PDF staged in `_inbox/` and verify every page is present and readable.
- Keep PDF, JPEG, or PNG when readable. Convert HEIC or another unsupported format to a readable PDF, JPEG, or PNG staged in `_inbox/`, and verify the conversion.
- Name the canonical file `YYYY-MM-DD-Record-ID.ext`, for example `2026-01-15-CN000002026011500000001.pdf`. Sanitize only characters Windows forbids (`< > : " / \ | ? *`), and trim surrounding whitespace and trailing periods.
- Move a canonical file into the Claim root only after its date, record ID, and Receipt Type are settled and step 2 has passed. Only then remove the inputs it was built from (page files, the unconverted original) from `_inbox/`.
- Leave an input that cannot be identified in `_inbox/`, with anything staged from it, and report it; never file a guess.

## Claim summary

Create exactly one summary, `claim-summary.md` in the Claim root, from the template copy. Never create date-level summaries or totals. Read `references/summary-format.md` before writing or changing a summary; it defines each section's content and the Claim Details columns. Sections, in this order: `## Claim name`, `## Claim ID`, `## CC/WBS Charging Account (OOE)`, `## Claim Totals`, `## Claim Details`, `## Reason Approval`, `## Payment Notes` (omitted when nothing needs explaining), `## Check Total`.

- `## Claim name`: the name the user gives. When none was given, propose one from the receipts and ask; never write an unconfirmed name.
- `## CC/WBS Charging Account (OOE)`: the account the user gives, or `<TODO>`. Never guess it or reuse one from an earlier Claim.

`ecs-add-expenses` appends `## ECS Entry Reconciliation` and `## ECS Modification Log`. This skill never edits them, except to append the bullets described under Changing an existing Claim, creating `## ECS Modification Log` at the end of the summary when it is absent.

## Reason and Receipt Type approval

Draft a separate English `Reason for expense` for every record, and keep them consistent within the Claim:

- One concise sentence framework, with the same voice, purpose clause, tense, and level of detail across rows.
- The item or service clause varies with each record's evidence, in this order of preference:
  1. the goods or services stated on the document or reliable accompanying evidence;
  2. a broad category reasonably supported by the merchant name (laboratory supplies, office furnishings, groceries, transport, delivery services), never a narrow product inferred from the merchant alone;
  3. the Claim's generic reason: one sentence in the common framework stating the Claim's overall purpose, drafted from the confirmed Claim name or given by the user. Show it above the review table; it is not stored separately.
- A passenger ride is transport, not a purchase: name the ride, its route, and why it was needed then, without `Urgent purchase of`. A verifier has sent back a ride worded as an urgent purchase.
- Every reason stays aligned with the Claim's overall purpose. Reuse one reason for all rows only when the evidence for every row is too vague for anything more specific.

Reason length: every English reason is 255 characters or fewer, counting spaces and punctuation. Count each value before writing, and rewrite rather than truncate.

Before writing any reason, output one complete review table in Claim order:

| # | Receipt / Record ID | Evidence or fallback used | Reason for expense (English; exact field value) | Gloss (review only, when wanted) | Receipt Type |
|---:|---|---|---|---|---|

- Include the gloss column only when the user or local rules ask for one: a rendering of each reason in the language they name, never stored or entered in ECS unless the user asks. Otherwise leave the column out.
- Mark rows using a fallback, and rows whose Receipt Type is not `Local Receipt (with GST)`.
- Ask the user to confirm or revise the whole table once, then stop. Silence, approval of other work, or a previous Claim's approval is not confirmation.

After explicit approval in the current session:

- Write each reason and Receipt Type into its row, and replace the `Pending:` line in `## Reason Approval` with `Approved by the user on YYYY-MM-DD for all <N> Claim Detail rows: <Record ID>, <Record ID>, ...` in Claim order.
- When a row is later added, removed, or replaced, a record's date or record ID changes, or a reason or Receipt Type changes, replace the approval line with `Pending: Claim Details changed on YYYY-MM-DD; reconfirmation required.` and get the complete revised table approved again. A replaced row can keep the row count, so never rely on the count. Other Claim Details changes, such as an amount or a statement-proven SGD amount, do not affect the approval. The one exception: a Receipt Type correction the user confirms after the Claim's first ECS entry (after a send-back, found during entry, or reported by an audit and then run as a separate correction task). `ecs-add-expenses` makes it in ECS, updates the record's `Receipt Type` cell and `## Payment Notes` bullet where they exist, and appends a note to the approval line instead of resetting it.
- When a row is removed, or replaced by a different record, its receipt file moves back to `_inbox/` and is reported, never deleted. Replacing the file of a record that stays in the Claim follows Changing an existing Claim instead.

## Changing an existing Claim

These rules apply to any Claim that already has a summary.

- **Find the target first.** Locate the record the user names in the named Claim; when it is not there, ask.
- **Claims already in ECS.** ECS holds a Claim's items when `## Claim ID` holds an ECS Claim ID and, in addition, the summary either has `## ECS Entry Reconciliation` or `## ECS Modification Log` or is in an older format. A Claim whose `## Claim ID` is `<TODO>` or a non-ECS note never counts. A change to such a Claim's summary must also be made in ECS or be marked as summary only; ask which unless the request says so. Before ECS holds any items, a change is an ordinary Claim Details change.
  - Also in ECS: append a dated bullet `pending ECS update: <Record ID>: <field> <old value> -> <new value>` to `## ECS Modification Log`, adding `, approved by the user on YYYY-MM-DD` when the change is a reason approved in the session, then invoke `ecs-add-expenses` when the request asked for the ECS change, or suggest it otherwise.
  - Summary only: append a dated bullet marked `summary only, not changed in ECS`, stating the field, the old and new values, and the approval given in the session.
- **Replacing a record's file** (for example a clearer receipt after a send-back): the user names the Claim and record, and the new file documents the same payment; a different payment is a row replaced by a different record instead. Step 2 does not apply, except that a changed record ID or date runs the step 2 already-claimed search. Compare the new file with the filed one by hash and content, show what differs, and replace only after the user confirms (git history keeps the old version; when git does not track the Claim, move the old file to `_inbox/` instead of overwriting it, and report it). Rename the file, and update its `Receipt File` cell, when the date, record ID, or extension changes. When the date, record ID, or amount changes, update the row; a changed date or record ID also resets the approval line. Then append a dated bullet to `## ECS Modification Log`: `pending ECS upload: <Record ID>: <old filename> -> <new filename>`, and invoke or suggest `ecs-add-expenses` as above.
- **Older formats.** A Claim is in an older format when its summary lacks `## Reason Approval` or the `Receipt Type` column; a Claim prepared with an earlier summary format is. Read `references/older-formats.md` before changing or migrating one; it defines what may change and how migration rebuilds the rows. Its questions:
  - A reason in a claim-level `## Reason for expense` section shared by several rows, when the request does not say which: ask whether to change it for all rows, change only this row, or migrate the Claim.
  - Migration happens only when the user asks for that Claim by name.
  - Migrating a Claim already in ECS: for a row whose reason was changed summary only, ask which reason to keep; for a row with an open `pending ECS update` or `pending ECS upload` bullet, ask whether to finish that ECS work first (suggest `ecs-add-expenses`) or keep ECS's old value.
  - Affected or migrated reasons get the review table and approval in the session.

Prohibited in any Claim: `source/`, `submission/`, or receipt-date folders, duplicate original and submitted copies, merged `receipts-YYYY-MM-DD.*` bundles, `receipts-YYYY-MM-DD-summary.md`, per-date totals or date-level sections, and sequence-only names such as `YYYY-MM-DD-01.pdf` when a record ID exists.

## Non-interactive sessions

- A question about a single input (its ID, date, Receipt Type, or a possible duplicate) does not end the run: leave that input in `_inbox/` and continue with the others.
- The first Claim-level gate (the Claim name, or approval of the reasons and Receipt Types) ends the run with verified inputs filed, undecided inputs in `_inbox/`, `## Claim name` at `<TODO>` unless given, every `Reason for expense` and `Receipt Type` cell empty, and the `Pending:` approval line.
- Report the proposed Claim name, the generic reason, the complete review table, and each pending question.

## Verification

After every write to a summary, run the checker from the repository toplevel, fix what it reports, and run it again until it exits 0:

```
python .agents/skills/ecs-prepare-claim/scripts/check_claim.py <Claim directory>
```

It checks file names, links, and types, stray files, section and row order, amounts, both totals sections, reason length, Receipt Type values, the approval list, and leftover placeholders. Exit 0 with a `Pending:` approval is normal before the user approves; read `notes` every time. Exit 2 means the summary cannot be parsed, exit 3 an older format; check that, or any summary when Python is missing, by hand. Never change a receipt's value only to make the checker pass: go back to the document.

It reads only the summary, so confirm the rest yourself:

- Each row's date, record ID, and amounts match its receipt, compared with the document again after writing, and the Claim Totals sentence names the records counted in both currencies.
- The Claim name was given or confirmed by the user; the OOE is the user's value or `<TODO>`.
- No record appears in another Claim unless the user confirmed it is different, and no input filed into this Claim remains in `_inbox/`.
- Every possible double payment is settled and recorded in `## Payment Notes`, apart from pairs settled by local rules.
- Every reason is approved, receipt-specific (or `kept from ECS` after migration), and in the common framework, and every Receipt Type follows step 1.
- No prohibited output remains.

# Hard rules

* NEVER file a guessed record ID, date, or Receipt Type; ask, and leave the input in `_inbox/`.
* NEVER remove an input from `_inbox/` before its canonical file is filed (step 3), and never delete the receipt file of a removed row; `_inbox/` is untracked.
* NEVER merge distinct records, copy the template over an existing Claim, or create a prohibited output.
* NEVER write an unconfirmed Claim name, a guessed or reused OOE, an invented currency conversion, or a reason or Receipt Type the user has not approved in the current session.
* NEVER change another Claim except as described under Changing an existing Claim, and never change a Claim that ECS holds items for without a `pending ECS update`, `pending ECS upload`, or `summary only, not changed in ECS` bullet.
* NEVER record or search merchant-wide values or card terminal, approval, and RRN numbers, and never ask about matches that local rules settle.
* NEVER work in ECS; that belongs to `ecs-add-expenses`.
