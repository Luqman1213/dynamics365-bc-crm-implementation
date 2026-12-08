"""Data migration check for Business Central: customers, vendors and items before import.

Legacy data is checked against the target setup (posting groups, payment terms, Swiss rules)
before it is loaded with configuration packages. Every error is reported with file, record and
field, so the data owner in the customer's team can correct it in the source.

    python migration/validate.py migration/data --report migration/validation_report.csv
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path

# ---- target configuration in Business Central (see docs/03_Business_Central_Einrichtung.md) ----
EU = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT", "LU",
      "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}
CURRENCIES = {"", "CHF", "EUR", "USD"}       # blank = local currency (CHF)
PAYMENT_TERMS = {"10T", "30T", "30T2%", "VORAUS"}
VAT_PROD_GROUPS = {"NORMAL": 8.1, "REDUZIERT": 2.6, "BEHERBERGUNG": 3.8, "OHNE": 0.0}
GEN_PROD_GROUPS = {"HANDEL", "DIENSTL"}
UNITS = {"STK", "KG", "L", "M", "STD", "PAK"}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")


def bus_posting_group(country: str) -> str:
    """Business posting group (Gen. and VAT) derived from the country."""
    if country == "CH" or country == "LI":
        return "INLAND"
    return "EU" if country in EU else "AUSLAND"


def valid_uid(uid: str) -> bool:
    """Swiss company identification number CHE-123.456.789 with modulo-11 check digit.

    Optional suffix ' MWST' (VAT number) is accepted.
    """
    m = re.fullmatch(r"CHE-(\d{3})\.(\d{3})\.(\d{3})( MWST)?", uid.strip())
    if not m:
        return False
    digits = [int(c) for c in "".join(m.groups()[:3])]
    weights = [5, 4, 3, 2, 7, 6, 5, 4]
    rest = sum(d * w for d, w in zip(digits[:8], weights, strict=True)) % 11
    check = 11 - rest
    if check == 11:
        check = 0
    return check != 10 and check == digits[8]


def valid_iban(iban: str) -> bool:
    """IBAN check (ISO 13616, modulo 97); Swiss and Liechtenstein IBANs have 21 characters."""
    s = iban.replace(" ", "").upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", s):
        return False
    if s[:2] in ("CH", "LI") and len(s) != 21:
        return False
    num = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(num) % 97 == 1


@dataclass
class Issue:
    file: str
    record: str
    field: str
    message: str


def _read(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def _duplicates(rows: list[dict], key: str, file: str) -> list[Issue]:
    seen, out = set(), []
    for r in rows:
        if r[key] in seen:
            out.append(Issue(file, r[key], key, "duplicate number"))
        seen.add(r[key])
    return out


def check_partners(rows: list[dict], file: str, vendor: bool = False) -> list[Issue]:
    issues = _duplicates(rows, "No", file)
    for r in rows:
        rec = r["No"]

        def add(field: str, msg: str, rec: str = rec) -> None:
            issues.append(Issue(file, rec, field, msg))

        if not r["Name"].strip():
            add("Name", "name is mandatory")
        country = r["CountryCode"].strip().upper()
        if not re.fullmatch(r"[A-Z]{2}", country):
            add("CountryCode", f"invalid ISO country code '{r['CountryCode']}'")
        if country in ("CH", "LI") and not re.fullmatch(r"\d{4}", r["PostCode"].strip()):
            add("PostCode", f"Swiss post code must have 4 digits, got '{r['PostCode']}'")
        expected = bus_posting_group(country)
        if r["BusPostingGroup"] != expected:
            add("BusPostingGroup", f"'{r['BusPostingGroup']}' does not match country {country}, expected {expected}")
        if r["UID"].strip() and not valid_uid(r["UID"]):
            add("UID", f"invalid Swiss UID '{r['UID']}'")
        if r["CurrencyCode"] not in CURRENCIES:
            add("CurrencyCode", f"currency '{r['CurrencyCode']}' not set up")
        if r["PaymentTerms"] not in PAYMENT_TERMS:
            add("PaymentTerms", f"payment terms '{r['PaymentTerms']}' not set up")
        if r["Email"].strip() and not EMAIL_RE.match(r["Email"].strip()):
            add("Email", f"invalid e-mail '{r['Email']}'")
        if vendor:
            if not r["IBAN"].strip():
                add("IBAN", "IBAN is mandatory for vendors (payment proposals)")
            elif not valid_iban(r["IBAN"]):
                add("IBAN", f"invalid IBAN '{r['IBAN']}'")
        else:
            try:
                if float(r["CreditLimitLCY"] or 0) < 0:
                    add("CreditLimitLCY", "credit limit must not be negative")
            except ValueError:
                add("CreditLimitLCY", f"not a number: '{r['CreditLimitLCY']}'")
    return issues


def check_items(rows: list[dict], file: str = "items.csv") -> list[Issue]:
    issues = _duplicates(rows, "No", file)
    for r in rows:
        rec = r["No"]
        if not r["Description"].strip():
            issues.append(Issue(file, rec, "Description", "description is mandatory"))
        if r["BaseUnitOfMeasure"] not in UNITS:
            issues.append(Issue(file, rec, "BaseUnitOfMeasure", f"unit '{r['BaseUnitOfMeasure']}' not set up"))
        if r["GenProdPostingGroup"] not in GEN_PROD_GROUPS:
            issues.append(Issue(file, rec, "GenProdPostingGroup", f"'{r['GenProdPostingGroup']}' not set up"))
        if r["VATProdPostingGroup"] not in VAT_PROD_GROUPS:
            issues.append(Issue(file, rec, "VATProdPostingGroup", f"'{r['VATProdPostingGroup']}' not set up"))
        try:
            if float(r["UnitPrice"]) < 0:
                issues.append(Issue(file, rec, "UnitPrice", "price must not be negative"))
        except ValueError:
            issues.append(Issue(file, rec, "UnitPrice", f"not a number: '{r['UnitPrice']}'"))
    return issues


def validate(folder: Path) -> list[Issue]:
    issues: list[Issue] = []
    issues += check_partners(_read(folder / "customers.csv"), "customers.csv")
    issues += check_partners(_read(folder / "vendors.csv"), "vendors.csv", vendor=True)
    issues += check_items(_read(folder / "items.csv"))
    return issues


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate migration data for Business Central")
    ap.add_argument("folder", type=Path)
    ap.add_argument("--report", type=Path, help="write the issue list as CSV (for the data owners)")
    args = ap.parse_args(argv)
    issues = validate(args.folder)
    if args.report:
        with open(args.report, "w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh, delimiter=";")
            w.writerow(["File", "Record", "Field", "Message"])
            w.writerows([i.file, i.record, i.field, i.message] for i in issues)
    for i in issues:
        print(f"{i.file:<14} {i.record:<10} {i.field:<20} {i.message}")
    print(f"\n{len(issues)} issue(s) found" if issues else "All records valid - ready for import")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
