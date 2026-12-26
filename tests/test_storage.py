import pytest
import csv
from storage import load_sales, save_report

@pytest.mark.parametrize("content,expected_len", [
    ("date,product,category,price,qty\n2026-12-01,хлеб,еда,50,2\n", 1),
    ("date,product,category,price,qty\n2026-12-01,хлеб,еда,50,2\n2026-12-02,молоко,еда,80,1\n", 2),
])
def test_load_sales_param(tmp_path, content, expected_len):
    p = tmp_path / "sales.csv"
    p.write_text(content, encoding="utf-8")
    rows = load_sales(str(p))
    assert len(rows) == expected_len

def test_load_sales_missing_column(tmp_path):
    p = tmp_path / "bad.csv"
    p.write_text("date,product,price\n2026-12-01,хлеб,50\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_sales(str(p))

def test_save_report(tmp_path):
    p = tmp_path / "report.csv"
    rows = [{"product": "хлеб", "revenue": 100.0}]
    save_report(str(p), rows)
    with open(p, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        data = list(reader)
    assert data[0]["product"] == "хлеб"
    assert float(data[0]["revenue"]) == 100.0