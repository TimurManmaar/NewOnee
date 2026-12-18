import pytest
from sales_data import add_sale, total_revenue, add_product, get_expensive_products

def test_add_sale():
    sales = []
    s = {"product": "сыр", "price": 100, "qty": 2}
    add_sale(sales, s)
    assert len(sales) == 1
    assert sales[0]["product"] == "сыр"


def test_total_revenue():
    sales = [
        {"product": "хлеб", "price": 50, "qty": 2},
        {"product": "молоко", "price": 80, "qty": 1}
    ]
    assert total_revenue(sales) == 180


def test_add_product():
    products = {"хлеб", "молоко"}
    add_product(products, "сыр")
    assert "сыр" in products

    add_product(products, "хлеб")
    assert len(products) == 3


def test_expensive():
    revenue = {
        "хлеб": 400,
        "молоко": 600,
        "сыр": 1000
    }
    result = get_expensive_products(revenue)
    assert "молоко" in result
    assert "сыр" in result
    assert "хлеб" not in result
    assert len(result) == 2