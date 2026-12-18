import random
import data
import sales_data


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
            sale_record = {"product": product_name, "price": price, "qty": qty}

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