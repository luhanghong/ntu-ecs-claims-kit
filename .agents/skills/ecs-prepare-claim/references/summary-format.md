# Claim summary format

Loaded from `ecs-prepare-claim/SKILL.md`. Read this file before writing or changing a `claim-summary.md`; `ecs-add-expenses` reads it for the summary format. The section order, the Claim name and OOE questions under Claim summary, and the Hard rules in `SKILL.md` remain in force throughout.

## Sections

1. `## Claim name`: the name the user gives; the template holds `<TODO>`. When none was given, propose one from the receipts and ask; never write an unconfirmed name.
2. `## Claim ID`: `<TODO>` until ECS assigns an ECS Claim ID (such as `GE00000000`). When the user says the receipts will not be claimed by the user in ECS, for example because they go to a colleague, write `Not in ECS:` and the reason.
3. `## CC/WBS Charging Account (OOE)`: the account the user gives, or `<TODO>`. Never guess it or reuse one from an earlier Claim.
4. `## Claim Totals`: one record count per document kind (for example Alibaba tax invoice, Cainiao receipt, commercial invoice, retail receipt, ride or delivery receipt), then a `| Measure | CNY | SGD |` table of documented amounts paid, with `Not provided` for a currency no document in that measure states, then one sentence naming the records counted in both columns, so CNY and SGD are not read as additive, or `No record states both CNY and SGD.`
5. `## Claim Details`: one row per record, in Claim order (Receipt Date ascending, then Record ID), with exactly these columns: `Receipt Date`, `Record ID`, `Receipt File` (a link to the canonical file), `Reason for expense`, `Amount Paid CNY`, `Amount Paid SGD`, `Receipt Type`, `Related IDs`.
   - Fill each `Amount Paid` column with the amount the document states in that currency, and `-` for a currency it does not state. Never invent a conversion. When the SGD figure is an invoice-stated equivalent, it goes in the column as printed.
   - When the user supplies a document stating the SGD amount actually paid for a record that states no SGD amount, such as a card statement, write that amount in `Amount Paid SGD` and add a `## Payment Notes` bullet naming the document (issuer, date, amount). The statement is not filed as a second receipt file; `ecs-add-expenses` may then enter the record in SGD.
   - Receipts are normally in CNY or SGD. A record in another currency adds an `Amount Paid <code>` column (for example `Amount Paid USD`) after `Amount Paid CNY`, with a matching Claim Totals column and Check Total line; that currency follows every CNY rule.
6. `## Reason Approval`: the approval line (Reason and Receipt Type approval in `SKILL.md`).
7. `## Payment Notes`: one bullet per record whose payment needs explaining (a grand total that differs from the amount paid, fees, vouchers, coupons, a missing SGD equivalent, a No Receipt record), plus the step 2 decisions and the notes local rules require. Omit the section when nothing needs explaining.
8. `## Check Total`: the record count, the sum of each currency written out term by term, and the receipt file count.
