from tabulate import tabulate


def f12():
    rows = [
        ["Ноутбук", 25000],
        ["Миша", 650],
        ["Клавіатура", 1200],
    ]
    print(tabulate(rows, headers=["Товар", "Ціна, грн"], tablefmt="grid"))
