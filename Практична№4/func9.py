import qrcode


def f9():
    data = input("Введіть текст або посилання для QR-коду: ").strip()
    if not data:
        print("Дані не можуть бути порожніми.")
        return

    image = qrcode.make(data)
    filename = "my_qr_code.png"
    image.save(filename)
    print(f"QR-код збережено у файл: {filename}")
