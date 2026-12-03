import json
from datetime import datetime


def f7():
    data = {
        "project": "Python Utility Toolkit",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "status": "active",
    }
    filename = "project_data.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    with open(filename, "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    print("Дані з JSON-файлу:")
    print(json.dumps(loaded_data, ensure_ascii=False, indent=4))
