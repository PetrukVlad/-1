import os


def f2():
    print("Файли поточної папки:")
    for filename in sorted(os.listdir(".")):
        print("-", filename)
