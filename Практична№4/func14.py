import requests


def f14():
    url = input("Введіть адресу сайту (наприклад, https://example.com): ").strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    response = requests.get(url, timeout=10)
    print(f"Статус відповіді: {response.status_code}")
    print(f"Адреса після запиту: {response.url}")
