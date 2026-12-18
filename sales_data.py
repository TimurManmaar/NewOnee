import random

def show_help():
    print("Доступные команды:")
    print("  sell <товар> <цена> <кол-во> - добавить продажу")
    print("  report - показать выручку, средний чек и список продаж")
    print("  tip - получить случайный совет")
    print("  expensive - показать товары с выручкой > 500")
    print("  upper - показать все товары в верхнем регистре")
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