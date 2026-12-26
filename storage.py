import csv

REQUIRED_COLUMNS = {"date", "product", "category", "price", "qty"}

def load_sales(path):
    rows = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV-файл пуст или не содержит заголовков")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError(f"В CSV отсутствуют колонки: {', '.join(sorted(missing))}")
        for row in reader:
            rows.append({
                "date": row["date"],
                "product": row["product"],
                "category": row["category"],
                "price": float(row["price"]),
                "qty": int(row["qty"]),
            })
    return rows

def save_report(path, rows):
    if not rows:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("product,revenue\n")
        return
    fieldnames = list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)