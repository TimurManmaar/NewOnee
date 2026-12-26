import random

def show_help():
    print("Доступные команды:")
    print("  sell <товар> <цена> <кол-во> - добавить продажу")
    print("  report - показать выручку, средний чек и список продаж")
    print("  tip - получить случайный совет")
    print("  expensive - товары с выручкой > 500")
    print("  upper - товары в верхнем регистре")
    print("  top_products <N> - топ-N товаров по выручке")
    print("  load <путь> - загрузить продажи из CSV")
    print("  save_report <путь> - сохранить отчёт в CSV")
    print("  exit - выход")

def add_sale(sales, s):
    sales.append(s)

def total_revenue(sales):
    return sum([s["price"] * s["qty"] for s in sales])

def add_product(products, p):
    products.add(p)

def get_expensive_products(revenue):
    return [p for p, r in revenue.items() if r > 500]

def get_upper_products(products):
    return [p.upper() for p in products]

def generate_sales_list(sales):
    for s in sales:
        yield f"{s['product']}: {s['price']} x {s['qty']} = {s['price'] * s['qty']}"

def average(revenue, count, default=0.0):
    if count == 0:
        return default
    return revenue / count

def random_tip():
    choice = random.randint(1, 3)
    if choice == 1:
        return "Совет: Делайте скидки на скоропортящиеся товары."
    elif choice == 2:
        return "Совет: Ставьте хлеб ближе к кассе."
    else:
        return "Совет: Предлагайте сопутствующие товары."

def sales_for_period(sales, start_date, end_date):
    return [
        s for s in sales
        if start_date <= s["date"] <= end_date
    ]

def products_above_revenue(sales, threshold):
    totals = {}
    for s in sales:
        totals[s["product"]] = totals.get(s["product"], 0) + s["price"] * s["qty"]
    return [
        p if totals[p] > threshold else None
        for p in totals
    ]

def products_above_revenue_clean(sales, threshold):
    totals = {}
    for s in sales:
        totals[s["product"]] = totals.get(s["product"], 0) + s["price"] * s["qty"]
    return [
        p for p in totals
        if totals[p] > threshold
    ]

def product_categories(sales):
    return [
        s["category"] for s in sales
    ]

def top_products_generator(sales, n):
    totals = {}
    for s in sales:
        totals[s["product"]] = totals.get(s["product"], 0) + s["price"] * s["qty"]
    sorted_items = sorted(totals.items(), key=lambda x: x[1], reverse=True)
    for p, r in sorted_items[:n]:
        yield f"{p}: {r}"