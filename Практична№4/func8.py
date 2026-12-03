import math


def f8():
    radius = float(input("Введіть радіус круга: "))
    if radius < 0:
        print("Радіус не може бути від'ємним.")
        return
    area = math.pi * math.pow(radius, 2)
    print(f"Площа круга: {area:.2f}")
