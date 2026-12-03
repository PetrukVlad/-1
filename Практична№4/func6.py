from PIL import Image, ImageOps


def f6():
    filename = input("Введіть назву файлу зображення: ").strip()
    with Image.open(filename) as image:
        thumbnail = ImageOps.contain(image.convert("RGB"), (300, 300))
        output_name = "thumbnail.jpg"
        thumbnail.save(output_name)
    print(f"Мініатюру збережено: {output_name}")
