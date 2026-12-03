from faker import Faker


def f3():
    fake = Faker("uk_UA")
    print("Ім'я:", fake.name())
    print("Адреса:", fake.address())
    print("Електронна пошта:", fake.email())
