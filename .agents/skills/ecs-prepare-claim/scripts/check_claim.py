# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Check a Claim directory against its claim-summary.md and plan its ECS entry.

Read-only: it never changes the Claim. It covers what can be computed (files,
amounts, totals, reason length, approval list); it does not read the receipts,
so it cannot tell whether a summary value matches the document.
"""

import argparse
import datetime
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

EXIT_OK, EXIT_PROBLEMS, EXIT_USAGE, EXIT_OLDER_FORMAT = 0, 1, 2, 3
SUMMARY = "claim-summary.md"
SYSTEM_FILES = {".DS_Store", "Thumbs.db", "Desktop.ini", "desktop.ini"}
MAX_REASON = 255
FILE_TYPES = {".pdf", ".jpg", ".jpeg", ".png"}
RECEIPT_TYPES = (
    "Local Receipt (with GST)",
    "Receipt (Foreign / Local Without GST)",
    "No Receipt",
)
FIXED_COLUMNS = ["Receipt Date", "Record ID", "Receipt File", "Reason for expense"]
LAST_COLUMNS = ["Receipt Type", "Related IDs"]
SECTIONS = [
    "Claim name",
    "Claim ID",
    "CC/WBS Charging Account (OOE)",
    "Claim Totals",
    "Claim Details",
    "Reason Approval",
    "Payment Notes",
    "Check Total",
    "ECS Entry Reconciliation",
    "ECS Modification Log",
]
OPTIONAL_SECTIONS = {"Payment Notes", "ECS Entry Reconciliation", "ECS Modification Log"}


class UsageError(Exception):
    """The input cannot be checked at all."""


def split_sections(text):
    parts = re.split(r"^## (.+?)[ \t]*$", text, flags=re.M)
    names = parts[1::2]
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise UsageError(f"section appears more than once: {', '.join(repeated)}")
    return {name: body.strip() for name, body in zip(names, parts[2::2])}


def bullets(body):
    """Return top-level bullets, each joined with its continuation lines."""
    return [" ".join(b.split()) for b in re.split(r"^- ", body, flags=re.M)[1:]]


def sanitized(record_id):
    """Drop what Windows forbids in a filename, for comparison only."""
    return re.sub(r'[<>:"/\\|?*\s._-]', "", record_id)


def table_rows(body):
    rows = []
    for line in body.splitlines():
        if line.startswith("|"):
            cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            rows.append([cell.strip().replace("\\|", "|") for cell in cells])
    return rows


def amount(cell):
    """Return a Decimal, or None for '-' (currency not stated)."""
    if cell == "-":
        return None
    if not re.fullmatch(r"\d{1,3}(,\d{3})*\.\d{2}|\d+\.\d{2}", cell):
        raise InvalidOperation(cell)
    return Decimal(cell.replace(",", ""))


def check_row(row, currencies, claim_dir, pending, problems):
    record = row["Record ID"]

    def bad(message):
        problems.append(f"{record}: {message}")

    try:
        date = datetime.date.fromisoformat(row["Receipt Date"])
        if date > datetime.date.today():
            bad(f"receipt date {date} is after today")
    except ValueError:
        date = None
        bad(f"receipt date {row['Receipt Date']!r} is not YYYY-MM-DD")

    link = re.fullmatch(r"\[(.+?)\]\((.+)\)", row["Receipt File"])
    filename = link.group(2) if link else ""
    if not link or link.group(1) != filename:
        bad("Receipt File is not a link whose text equals its target")
    elif not filename.startswith(f"{row['Receipt Date']}-") or (
        Path(filename).stem != f"{row['Receipt Date']}-{record}"
        and (
            not re.search(r'[<>:"/\\|?*]', record)
            or sanitized(Path(filename).stem) != sanitized(f"{row['Receipt Date']}-{record}")
        )
    ):
        bad(f"file {filename} is not named <Receipt Date>-<Record ID>")
    elif Path(filename).suffix.lower() not in FILE_TYPES:
        bad(f"file {filename} is not PDF, JPEG, or PNG")
    elif not (claim_dir / filename).is_file():
        bad(f"file {filename} does not exist")

    amounts = {}
    for currency in currencies:
        cell = row[f"Amount Paid {currency}"]
        try:
            amounts[currency] = amount(cell)
        except InvalidOperation:
            amounts[currency] = None
            bad(f"Amount Paid {currency} {cell!r} is not a two-decimal amount or '-'")
    stated = [c for c in currencies if amounts[c] is not None]
    if not stated:
        bad("no amount in any currency")

    reason = row["Reason for expense"]
    if not reason:
        if not pending:
            bad("reason is empty although the reasons are approved")
    elif len(reason) > MAX_REASON:
        bad(f"reason has {len(reason)} characters; the limit is {MAX_REASON}")
    if row["Receipt Type"] not in RECEIPT_TYPES and (row["Receipt Type"] or not pending):
        bad(f"Receipt Type must be one of: {'; '.join(RECEIPT_TYPES)}")
    if not row["Related IDs"]:
        bad("Related IDs is empty; write '-' when there are none")

    # A stated SGD amount always wins: any other currency is converted by ECS.
    entry = "SGD" if amounts.get("SGD") is not None else (stated[0] if stated else None)
    return {
        "date": row["Receipt Date"],
        "record_id": record,
        "file": filename,
        "currency": entry,
        "amount": str(amounts[entry]) if entry else None,
        "also_states": [c for c in stated if c != entry],
        "receipt_type": row["Receipt Type"],
        "reason": reason,
        "_date": date,
        "_amounts": amounts,
    }


def check_totals(sections, rows, currencies, problems):
    totals = sections["Claim Totals"]
    match = re.search(r"^- Total record count: (\d+)", totals, re.M)
    if not match or int(match.group(1)) != len(rows):
        problems.append(f"Claim Totals: record count is not {len(rows)}")
    kinds = [int(n) for n in re.findall(r"^- (?!Total record).+ count: (\d+)", totals, re.M)]
    if sum(kinds) != len(rows):
        problems.append(f"Claim Totals: document kinds sum to {sum(kinds)}, not {len(rows)}")

    table = table_rows(totals)
    paid = [cells for cells in table[2:] if cells[0] == "Documented amount paid"]
    stated = dict(zip(table[0][1:], paid[0][1:])) if paid else {}
    check = sections["Check Total"]
    for label in ("Record count", "Receipt file count"):
        match = re.search(rf"^- {label}: (\d+)", check, re.M)
        if not match or int(match.group(1)) != len(rows):
            problems.append(f"Check Total: {label} is not {len(rows)}")

    for currency in currencies:
        values = [r["_amounts"][currency] for r in rows if r["_amounts"][currency] is not None]
        expected = sum(values, Decimal("0.00"))
        cell = stated.get(currency, "")
        wanted = f"{expected:,.2f}" if values else "Not provided"
        if cell != wanted:
            problems.append(f"Claim Totals: {currency} is {cell or 'missing'}, expected {wanted}")
        if not values:
            continue
        match = re.search(rf"^- Amount paid {currency}: (.+)$", check, re.M)
        numbers = re.findall(r"[\d,]+\.\d{2}", match.group(1)) if match else []
        terms = [Decimal(n.replace(",", "")) for n in numbers]
        # Term order is free. A single term may be written with or without its sum.
        complete = terms[-1:] == [expected] and sorted(terms[:-1]) == sorted(values)
        if not complete and not (len(values) == 1 and terms == values):
            problems.append(f"Check Total: {currency} terms or sum differ from Claim Details ({expected:,.2f})")


def check_claim(claim_dir):
    path = claim_dir / SUMMARY
    if not path.is_file():
        raise UsageError(f"{path} not found; pass a Claim directory such as claims/2026-01-31")
    text = path.read_text(encoding="utf-8")
    sections = split_sections(text)
    table = table_rows(sections.get("Claim Details", ""))
    header = table[0] if table else []
    if "Reason Approval" not in sections or "Receipt Type" not in header:
        return None
    for name in SECTIONS:
        if name not in sections and name not in OPTIONAL_SECTIONS:
            raise UsageError(f"section '## {name}' is missing from {path}")

    problems, notes = [], []
    prefix = "Amount Paid "
    currencies = [c[len(prefix):] for c in header if c.startswith(prefix)]
    if header != FIXED_COLUMNS + [prefix + c for c in currencies] + LAST_COLUMNS or not {"CNY", "SGD"} <= set(currencies):
        raise UsageError(f"Claim Details columns are not the current format: {header}")

    if list(sections) != [name for name in SECTIONS if name in sections]:
        problems.append(f"sections are out of order or unknown; the order is: {', '.join(SECTIONS)}")

    approval = sections["Reason Approval"]
    pending = approval.startswith("Pending:")
    rows = []
    for cells in table[2:]:
        if len(cells) != len(header):
            raise UsageError(f"Claim Details row has {len(cells)} cells, expected {len(header)}: {cells[:2]}")
        rows.append(check_row(dict(zip(header, cells)), currencies, claim_dir, pending, problems))
    if not rows:
        raise UsageError("Claim Details has no rows")

    order = [(r["date"], r["record_id"]) for r in rows]
    if order != sorted(order):
        problems.append("Claim Details: rows are not in Receipt Date, then Record ID order")
    for key in sorted({k for k in order if order.count(k) > 1}):
        problems.append(f"Claim Details: {key[0]} {key[1]} appears more than once")
    extra = sorted({p.name for p in claim_dir.iterdir()} - {r["file"] for r in rows} - {SUMMARY} - SYSTEM_FILES)
    if extra:
        problems.append(f"files without a row: {', '.join(extra)}")

    match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})", claim_dir.name)
    dates = [r["_date"] for r in rows if r["_date"]]
    if not match:
        problems.append(f"directory {claim_dir.name} is not named YYYY-MM-DD")
    elif dates and match.group(1) < max(dates).isoformat():
        notes.append(f"the Claim date is before the latest receipt date {max(dates)}; keep it only if the user gave it")

    check_totals(sections, rows, currencies, problems)

    ids = [r["record_id"] for r in rows]
    if pending:
        notes.append("reasons are not approved: " + approval.splitlines()[0])
    else:
        match = re.match(r"Approved by the user on \d{4}-\d{2}-\d{2} for all (\d+) Claim Detail rows: ([^;\n]+)", approval)
        if not match:
            problems.append("Reason Approval: no 'Approved by the user on ...' or 'Pending:' line")
        elif int(match.group(1)) != len(ids) or match.group(2).strip().rstrip(".").split(", ") != ids:
            problems.append("Reason Approval: the count or Record ID list differs from Claim Details")

    # A NO-ID number restarts on each date, so one ID can need several bullets.
    payment_notes = bullets(sections.get("Payment Notes", ""))
    unreceipted = [r["record_id"] for r in rows if r["receipt_type"] == "No Receipt"]
    for record in sorted(set(unreceipted)):
        token = re.compile(rf"(?<![\w-]){re.escape(record)}(?![\w-])")
        found = sum(bool(token.search(b)) for b in payment_notes)
        if found < unreceipted.count(record):
            problems.append(f"{record}: {unreceipted.count(record)} No Receipt row(s) but {found} Payment Notes bullet(s)")
    for name in SECTIONS[:3]:
        if sections[name] == "<TODO>":
            notes.append(f"{name} is <TODO>")
        elif not sections[name]:
            problems.append(f"section '## {name}' is empty; write its value or <TODO>")
    if any("<TODO>" in body for name, body in sections.items() if name not in SECTIONS[:3]):
        problems.append(f"<TODO> is allowed only in: {', '.join(SECTIONS[:3])}")
    placeholders = sorted(set(re.findall(r"<[A-Z][^>\n]*>", text)) - {"<TODO>"})
    if placeholders:
        problems.append(f"template placeholders remain: {', '.join(placeholders)}")
    overrides = [
        bullet for bullet in bullets(sections.get("ECS Modification Log", ""))
        if re.search(r"pending ECS (update|upload)|summary only, not changed in ECS", bullet)
    ]
    if overrides:
        notes.append("ECS may hold other values than these rows and entry_plan; apply log_overrides by hand")

    pairs = {}
    for row in rows:
        pairs.setdefault((row["date"], row["currency"], row["amount"]), []).append(row["record_id"])
    by_currency = {}
    for row in rows:
        if row["currency"]:
            group = by_currency.setdefault(row["currency"], {"rows": 0, "sum": Decimal("0.00")})
            group["rows"] += 1
            group["sum"] += Decimal(row["amount"])
    return {
        "claim": claim_dir.name,
        "claim_name": sections["Claim name"],
        "claim_id": sections["Claim ID"],
        "charging_account": sections["CC/WBS Charging Account (OOE)"],
        "ok": not problems,
        "approved": not pending,
        "problems": problems,
        "notes": notes,
        "record_count": len(rows),
        "longest_reason": max(len(r["reason"]) for r in rows),
        "entry_plan": {c: {"rows": g["rows"], "sum": str(g["sum"])} for c, g in by_currency.items()},
        "stated_in_sgd_and_another_currency": sum(bool(r["also_states"]) and r["currency"] == "SGD" for r in rows),
        "receipt_types": {t: n for t in RECEIPT_TYPES if (n := sum(r["receipt_type"] == t for r in rows))},
        "same_date_and_amount": [
            {"date": k[0], "currency": k[1], "amount": k[2], "record_ids": v} for k, v in pairs.items() if len(v) > 1
        ],
        "log_overrides": overrides,
        "entry_rows": [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows],
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "exit codes:\n"
            "  0  every check passed (read 'notes' all the same)\n"
            "  1  problems found; each one is listed in 'problems'\n"
            "  2  bad arguments or a summary that cannot be parsed\n"
            "  3  older-format summary; check it by hand\n\n"
            "examples:\n"
            "  python scripts/check_claim.py claims/2026-01-31\n"
            "  python scripts/check_claim.py claims/2026-01-31 --rows-out <temporary-dir>/rows.json"
        ),
    )
    parser.add_argument("claim_dir", type=Path, help="Claim directory holding claim-summary.md")
    parser.add_argument(
        "--rows-out", type=Path, metavar="FILE",
        help="write the ECS entry rows as JSON to FILE, outside the Claim directory, "
        "replacing an existing FILE; "
        "written only when every check passes and the reasons are approved",
    )
    args = parser.parse_args()
    claim_dir = args.claim_dir.resolve()
    if args.rows_out and claim_dir in args.rows_out.resolve().parents:
        parser.error("--rows-out must be outside the Claim directory")
    try:
        if args.rows_out:
            args.rows_out.unlink(missing_ok=True)  # never leave rows of an earlier run
        result = check_claim(claim_dir)
        if result is None:
            print(
                f"Error: {claim_dir.name} has an older-format summary (no '## Reason Approval' "
                "or no 'Receipt Type' column); check it by hand.",
                file=sys.stderr,
            )
            return EXIT_OLDER_FORMAT
        rows = result.pop("entry_rows")
        if args.rows_out:
            if result["ok"] and result["approved"]:
                args.rows_out.write_text(json.dumps(rows, indent=1), encoding="utf-8")
                result["rows_out"] = str(args.rows_out)
            else:
                reason = "get the reasons approved first" if result["ok"] else "fix the problems first"
                print(f"rows not written: {reason}", file=sys.stderr)
    except (UsageError, OSError, UnicodeDecodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return EXIT_USAGE
    print(json.dumps(result, indent=2))
    return EXIT_OK if result["ok"] else EXIT_PROBLEMS


if __name__ == "__main__":
    sys.exit(main())
