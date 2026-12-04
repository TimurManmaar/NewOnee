import random

def show_help():
    print("Доступные команды:")
    print("  sell <товар> <цена> <кол-во> - добавить продажу")
    print("  report - показать выручку и средний чек")
    print("  tip - получить случайный совет")
    print("  exit - выход")

def add_sale(revenue, count, price, qty):
    new_revenue = revenue + (price * qty)
    new_count = count + 1
    return new_revenue, new_count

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