from datetime import datetime


def f5():
    current = datetime.now()
    print("Поточна дата та час:", current.strftime("%d.%m.%Y %H:%M:%S"))
