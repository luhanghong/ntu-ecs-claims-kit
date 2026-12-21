# Record identification (Receipt workflow, step 1)

Loaded from `ecs-prepare-claim/SKILL.md`. Read this file at step 1, before identifying any input; `ecs-add-expenses` also reads its Receipt Type rule. The questions listed at step 1 and the Hard rules in `SKILL.md` remain in force throughout.

## Record ID and date

A partly visible or cut-off record ID is never a no-ID record: ask the user for the full ID, and leave the input in `_inbox/` when it cannot be supplied. Masked account, card, or phone numbers (such as `A/C ending 0000`) are not record IDs and never trigger this rule.

Then use the first rule that matches. Only labelled fields select a rule, never a document's title:

1. A field labelled as the document's invoice number (`Invoice No.`, Cainiao's `InvoiceNo`, JD's `INVOICE NO`): use its invoice date (`Invoice Date`, `InvoiceDate`, or `DATE OF ISSUE`) and invoice number, even when the document also lists order numbers. One invoice is one record.
2. A point-of-sale receipt from a shop: use the transaction date and `Receipt No.`. Without a `Receipt No.`, use the number printed as the receipt's own document number, such as the IKEA `Slip` (for example `00000ABC00000000001`; its `MERCHANDISE SALES/TAX INVOICE` heading does not make it an invoice) or the Harvey Norman `S.O #/Billing #`. Never use a `Trans`, `Transac`, or card authorization number.
3. An online order with no invoice number, such as a Shopee `Order Receipt`: use `Order Date` and `Order ID`, unless the user explicitly requests another date.
4. A ride or delivery app's own e-receipt: use the trip date and the `Booking ID` (Grab) or `Order ID` (Lalamove). A separate payment for the same trip, such as an extra charge paid to the driver, is not covered by this rule.
5. Payment evidence with no receipt issued (a bank or PayNow alert, a transfer screenshot): a no-receipt record, named `YYYY-MM-DD-NO-ID-NN.ext` (step 2).
6. Anything else printing several IDs: use the ID earlier Claims used for the same merchant; with no precedent, ask.

## Reading IDs

- An ambiguous glyph (`O`/`0`, `L` or `I`/`1`, `S`/`5`, `B`/`8`) is resolved from repeated text (the same ID elsewhere on the document, a barcode or QR text, an email subject) or by comparing it with letters and digits of the same font on the page. Thin or light fonts in app e-receipts are the known risk; the Grab `Booking ID` is printed once. When a glyph stays ambiguous, ask the user to confirm the ID, for example from the app.
- Extracted text can split a long ID across lines (JD's 16-digit order IDs). Rejoin it and check its digit count against the rendered page.

## Reading dates

- IKEA, Harvey Norman, and Shopee print day first, as DD/MM/YY with `/` or `.` (IKEA `03/02/26` is 2026-02-03; Harvey Norman `05.02.26` is 2026-02-05). A Shopee `Order ID` starts with the order date as YYMMDD (`260206...`), which confirms it.
- Alibaba, Cainiao, and JD print year first.
- For any other merchant, when a date could be read either way, settle it from other dates on the document, such as an email date or payment time, and ask when they do not.

## Receipt Type

Set it from what the document shows, and ask when it does not settle the type:

- `Local Receipt (with GST)`: a number labelled as a GST registration number, or a GST amount or line (Alibaba.com Singapore tax invoices, IKEA, Harvey Norman). A generic `Tax ID` or UEN, such as Lalamove's `Tax ID`, does not count.
- `Receipt (Foreign / Local Without GST)`: a foreign document, or a local one that shows no GST (Cainiao and JD receipts in CNY, Grab, Lalamove, Shopee).
- `No Receipt`: payment evidence with no receipt issued. Its `## Payment Notes` bullet states that no receipt was issued, how and why the amount was paid, and what the attached file shows; `ecs-add-expenses` drafts the ECS justification from it.

## Related IDs

Record in the row's `Related IDs` cell every order, shipment, transaction, or tracking number the document prints, other than the record ID itself (for example an Alibaba `Order Number`, JD order IDs, a Cainiao shipment number, an IKEA `Trans` and `Sales Order`, a Shopee tracking number). Write `-` when there are none. Never record merchant-wide values (step 2).
