import random
import sales_data

def main():
    random.seed(42)
    revenue = 0.0
    count = 0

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
            print("Выручка:", revenue)
            avg = sales_data.average(revenue, count)
            print("Средний чек:", avg)

        elif command == "tip":
            print(sales_data.random_tip())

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

            revenue, count = sales_data.add_sale(revenue, count, price, qty)

            print(f"Продано: {parts[1]} на сумму {price * qty}")

        else:
            print("Неизвестная команда. Введите 'exit' для выхода.")


if __name__ == "__main__":
    main()