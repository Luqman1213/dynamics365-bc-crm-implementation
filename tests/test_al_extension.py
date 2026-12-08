"""Static checks of the AL extension (AppSource / code-cop style rules that need no compiler)."""
import json
import re
from pathlib import Path

AL = Path(__file__).resolve().parents[1] / "al"
APP = json.loads((AL / "app.json").read_text())
SOURCES = {p.name: p.read_text() for p in (AL / "src").glob("*.al")}
OBJ_RE = re.compile(r'^(table|tableextension|page|pageextension|codeunit|enum|permissionset)\s+(\d+)\s+"([^"]+)"', re.M)


def objects():
    return [(m[0], int(m[1]), m[2]) for src in SOURCES.values() for m in OBJ_RE.findall(src)]


def test_object_ids_in_range_and_unique_per_type():
    lo, hi = APP["idRanges"][0]["from"], APP["idRanges"][0]["to"]
    seen = set()
    for typ, oid, _ in objects():
        assert lo <= oid <= hi, f"{typ} {oid} outside idRanges"
        assert (typ, oid) not in seen
        seen.add((typ, oid))


def test_names_use_affix_and_fit_30_chars():
    for _, _, name in objects():
        assert name.startswith("AWK "), name
        assert len(name) <= 30, name


def test_extension_fields_use_affix_and_id_range():
    lo, hi = APP["idRanges"][0]["from"], APP["idRanges"][0]["to"]
    for name, src in SOURCES.items():
        if ".TableExt." in name:
            for fid, fname in re.findall(r'field\((\d+);\s*"([^"]+)"', src):
                assert lo <= int(fid) <= hi and fname.startswith("AWK "), (name, fname)
                assert "DataClassification" in src


def test_page_fields_have_tooltips_and_application_area():
    for name, src in SOURCES.items():
        if ".PageExt." in name:
            n_fields = len(re.findall(r"\bfield\(", src))
            assert src.count("ToolTip =") == n_fields, name
            assert src.count("ApplicationArea =") == n_fields, name


def test_braces_balanced():
    for name, src in SOURCES.items():
        assert src.count("{") == src.count("}"), name
        assert len(re.findall(r"\bbegin\b", src)) == len(re.findall(r"\bend;", src)), name


def test_permission_set_covers_executable_objects():
    perm = SOURCES["AWKCRMExt.PermissionSet.al"]
    for typ, _, name in objects():
        if typ in ("page", "codeunit"):
            assert f'{typ} "{name}" = X' in perm, name
