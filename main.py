import random
import data
import sales_data
import storage

def main():
    random.seed(42)

    print("=== Анализ продаж магазина ===")
    sales_data.show_help()

    while True:
        line = input("> ").strip()
        if not line:
            continue

        parts = line.split()
        command = parts[0]

        if command == "exit":
            break

        elif command == "report":
            total = sales_data.total_revenue(data.sales)
            avg = sales_data.average(total, len(data.sales))
            print("Общая выручка:", total)
            print("Средний чек:", avg)
            print("--- Список продаж ---")
            for record in sales_data.generate_sales_list(data.sales):
                print(record)

        elif command == "tip":
            print(sales_data.random_tip())

        elif command == "expensive":
            expensive = sales_data.get_expensive_products(data.revenue)
            print("Товары с выручкой > 500:", expensive if expensive else "нет таких")

        elif command == "upper":
            upper_prods = sales_data.get_upper_products(data.products)
            print("Товары (в верхнем регистре):", upper_prods)

        elif command == "top_products":
            if len(parts) != 2:
                print("Ошибка: нужно top_products <N>")
                continue
            try:
                n = int(parts[1])
            except ValueError:
                print("Ошибка: N должно быть числом")
                continue
            print("--- Топ товаров ---")
            for item in sales_data.top_products_generator(data.sales, n):
                print(item)

        elif command == "load":
            if len(parts) != 2:
                print("Ошибка: нужно load <путь>")
                continue
            try:
                loaded = storage.load_sales(parts[1])
                data.sales = loaded
                data.products = {s["product"] for s in loaded}
                data.revenue = {}
                for s in loaded:
                    data.revenue[s["product"]] = data.revenue.get(s["product"], 0) + s["price"] * s["qty"]
                print(f"Загружено продаж: {len(loaded)}")
            except (FileNotFoundError, ValueError) as e:
                print("Ошибка загрузки:", e)

        elif command == "save_report":
            if len(parts) != 2:
                print("Ошибка: нужно save_report <путь>")
                continue
            totals = {}
            for s in data.sales:
                totals[s["product"]] = totals.get(s["product"], 0) + s["price"] * s["qty"]
            rows = [{"product": p, "revenue": r} for p, r in totals.items()]
            storage.save_report(parts[1], rows)
            print(f"Отчёт сохранён в {parts[1]}")

        elif command == "sell":
            if len(parts) != 4:
                print("Ошибка: нужно sell <товар> <цена> <кол-во>")
                continue
            try:
                price = float(parts[2])
                qty = int(parts[3])
            except ValueError:
                print("Ошибка: цена и кол-во должны быть числами")
                continue
            product_name = parts[1]
            sale_record = {
                "date": "2026-12-12",
                "product": product_name,
                "category": "прочее",
                "price": price,
                "qty": qty,
            }
            sales_data.add_sale(data.sales, sale_record)
            sales_data.add_product(data.products, product_name)
            if product_name in data.revenue:
                data.revenue[product_name] += price * qty
            else:
                data.revenue[product_name] = price * qty
            print(f"Продано: {product_name} на сумму {price * qty}")

        else:
            print("Неизвестная команда. Введите 'exit' для выхода.")

if __name__ == "__main__":
    main()