import pyfiglet


def f13():
    text = input("Введіть текст: ").strip() or "Python"
    print(pyfiglet.figlet_format(text))
