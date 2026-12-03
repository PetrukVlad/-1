import random


def f10():
    start = int(input("Початок діапазону: "))
    end = int(input("Кінець діапазону: "))
    if start > end:
        start, end = end, start
    print("Випадкове число:", random.randint(start, end))
