from pathlib import Path
import openpyxl
import pytest

BOM_PATH = Path("cad/final/SAHARA Wheelchair - BOM.xlsx")


def test_final1_directory_layout():
    required_dirs = [
        "cad_models",
        "cad/final/Parts",
        "cad/final/Materials",
        "ros2_ws/src",
        "arbitration",
        "fsm",
        "perception",
        "docs/report/chapters",
        "docs/images",
    ]
    for d in required_dirs:
        assert Path(d).is_dir(), f"Missing required directory: {d}"


def test_required_root_files():
    required_files = [
        "README.md",
        "THIRD_PARTY.md",
        "requirements-test.txt",
        ".gitignore",
    ]
    for f in required_files:
        assert Path(f).is_file(), f"Missing required root file: {f}"


@pytest.mark.skipif(not BOM_PATH.exists(), reason="BOM added in Group B PR")
def test_bom_sheets_and_part_rows():
    wb = openpyxl.load_workbook(BOM_PATH, data_only=True)
    assert wb.sheetnames == ["BOM", "Summary by Subsystem", "Notes"]

    ws = wb["BOM"]
    rows = list(ws.iter_rows(values_only=True))

    header_idx = None
    for idx, row in enumerate(rows):
        if row and row[0] == "Item" and "Part Name" in row:
            header_idx = idx
            break
    assert header_idx is not None, "Could not locate BOM header row"

    headers = [str(h).strip() if h is not None else "" for h in rows[header_idx]]
    col = {name: headers.index(name) for name in [
        "Item", "Part Name", "Subsystem", "Qty", "Unit Mass (kg)", "SOLIDWORKS File"
    ]}

    part_rows = []
    for row in rows[header_idx + 1:]:
        if not row or row[col["Item"]] is None:
            continue
        item_str = str(row[col["Item"]]).strip()
        if item_str.isdigit():
            part_rows.append(row)

    assert len(part_rows) == 51, f"Expected 51 part rows in BOM, found {len(part_rows)}"

    cad_final_root = Path("cad/final")
    for row in part_rows:
        item_num = row[col["Item"]]
        part_name = row[col["Part Name"]]
        subsystem = row[col["Subsystem"]]
        qty = row[col["Qty"]]
        unit_mass = row[col["Unit Mass (kg)"]]
        sw_file = row[col["SOLIDWORKS File"]]

        assert part_name is not None and str(part_name).strip() != "", f"Item {item_num}: empty Part Name"
        assert subsystem is not None and str(subsystem).strip() != "", f"Item {item_num}: empty Subsystem"
        assert isinstance(qty, (int, float)) and qty > 0, f"Item {item_num}: Qty must be > 0 (got {qty})"
        assert isinstance(unit_mass, (int, float)) and unit_mass >= 0, (
            f"Item {item_num}: Unit Mass (kg) must be >= 0 (got {unit_mass})"
        )
        assert sw_file is not None and str(sw_file).strip() != "", f"Item {item_num}: empty SOLIDWORKS File"

        rel_posix = str(sw_file).strip().replace("\\", "/")
        part_path = cad_final_root / rel_posix
        assert part_path.is_file(), f"Item {item_num}: missing SOLIDWORKS file {part_path}"
