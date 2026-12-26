import pytest
from sales_data import (
    sales_for_period,
    products_above_revenue_clean,
    product_categories,
    top_products_generator,
)

SALES = [
    {"date": "2026-12-01", "product": "хлеб", "category": "еда", "price": 50.0, "qty": 2},
    {"date": "2026-12-02", "product": "молоко", "category": "еда", "price": 80.0, "qty": 1},
    {"date": "2026-12-03", "product": "сыр", "category": "еда", "price": 300.0, "qty": 2},
]

@pytest.mark.parametrize("start,end,expected", [
    ("2026-12-01", "2026-12-01", 1),
    ("2026-12-01", "2026-12-02", 2),
    ("2026-12-04", "2026-12-05", 0),
])
def test_sales_for_period(start, end, expected):
    assert len(sales_for_period(SALES, start, end)) == expected

@pytest.mark.parametrize("threshold,expected_products", [
    (50,  {"хлеб", "молоко", "сыр"}),
    (100, {"сыр"}),
    (200, {"сыр"}),
    (1000, set()),
])
def test_products_above_revenue(threshold, expected_products):
    result = set(products_above_revenue_clean(SALES, threshold))
    assert result == expected_products

def test_product_categories():
    cats = product_categories(SALES)
    assert cats == ["еда", "еда", "еда"]

def test_top_products_generator():
    top = list(top_products_generator(SALES, 2))
    assert top[0].startswith("сыр:")
    assert top[1].startswith("хлеб:")

def test_revenue_matches_expected():
    total = sum(s["price"] * s["qty"] for s in SALES)
    assert total == 100.0 + 80.0 + 600.0