import wikipedia


def f15():
    wikipedia.set_lang("uk")
    query = input("Що знайти у Wikipedia? ").strip()
    if not query:
        print("Пошуковий запит порожній.")
        return

    try:
        print(wikipedia.summary(query, sentences=3, auto_suggest=True))
    except wikipedia.exceptions.DisambiguationError as error:
        print("Знайдено декілька варіантів:", ", ".join(error.options[:5]))
    except wikipedia.exceptions.PageError:
        print("Сторінку не знайдено.")
