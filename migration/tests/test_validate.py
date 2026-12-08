from pathlib import Path

import pytest
import validate as v

DATA = Path(__file__).resolve().parents[1] / "data"


@pytest.mark.parametrize("uid, ok", [
    ("CHE-116.125.346", True),
    ("CHE-116.125.346 MWST", True),
    ("CHE-108.832.543", False),      # wrong check digit
    ("CHE-116125346", False),        # wrong format
    ("DE123456789", False),
])
def test_swiss_uid(uid, ok):
    assert v.valid_uid(uid) is ok


@pytest.mark.parametrize("iban, ok", [
    ("CH93 0076 2011 6238 5295 7", True),
    ("DE89 3704 0044 0532 0130 00", True),
    ("CH93 0076 2011 6238 5295 8", False),    # wrong check digits
    ("CH93 0076 2011 6238 529", False),       # Swiss IBAN must have 21 characters
    ("", False),
])
def test_iban(iban, ok):
    assert v.valid_iban(iban) is ok


@pytest.mark.parametrize("country, group", [("CH", "INLAND"), ("LI", "INLAND"), ("DE", "EU"), ("US", "AUSLAND")])
def test_posting_group_from_country(country, group):
    assert v.bus_posting_group(country) == group


def test_sample_data_issues_are_all_found():
    found = {(i.file, i.record, i.field) for i in v.validate(DATA)}
    assert found == {
        ("customers.csv", "K10002", "No"),
        ("customers.csv", "K10004", "UID"),
        ("customers.csv", "K10005", "BusPostingGroup"),
        ("customers.csv", "K10007", "PostCode"),
        ("customers.csv", "K10007", "Email"),
        ("vendors.csv", "L20003", "IBAN"),
        ("vendors.csv", "L20004", "PaymentTerms"),
        ("vendors.csv", "L20004", "IBAN"),
        ("items.csv", "A-1003", "VATProdPostingGroup"),
        ("items.csv", "A-1004", "BaseUnitOfMeasure"),
        ("items.csv", "A-1005", "Description"),
    }


def test_report_and_exit_code(tmp_path):
    report = tmp_path / "report.csv"
    assert v.main([str(DATA), "--report", str(report)]) == 1
    lines = report.read_text(encoding="utf-8-sig").splitlines()
    assert lines[0] == "File;Record;Field;Message" and len(lines) == 12


def test_clean_data_passes(tmp_path):
    for name in ("customers.csv", "vendors.csv", "items.csv"):
        rows = (DATA / name).read_text(encoding="utf-8").splitlines()
        keep = [rows[0]] + [r for r in rows[1:] if r.split(";")[0] in
                            {"K10001", "K10003", "K10006", "L20001", "L20002", "A-1000", "A-1002", "D-2000"}]
        (tmp_path / name).write_text("\n".join(keep) + "\n", encoding="utf-8")
    assert v.validate(tmp_path) == []
