import json
import csv

def read_json(path):
    with open(path, encoding='utf-8') as file:
        requests = json.load(file)

        result = []
        for request in requests:
            result.append(normalize_request(request))
    return result

def read_csv(path):
    with open(path, encoding='utf-8', newline='') as file:
        requests = csv.DictReader(file)

        result = []
        for request in requests:
            result.append(normalize_request(request))

    return result

def normalize_request(request):
    request_id = str(request.get("id") or "").strip()
    text = str(request.get("text") or "").strip()

    if not request_id or not text:
        raise ValueError("Обращение должно содержать id и text")

    return {"id": request_id, "text": text}

def read_requests(path):
    if path.endswith(".json"):
        return read_json(path)
    elif path.endswith(".csv"):
        return read_csv(path)
    else:
        raise ValueError("Неподдерживаемый формат файла")

def normalize_text(text):
    return text.lower().replace("ё", "е")

def get_category(text):
    text = normalize_text(text)

    categories = {
        "access": ["войти", "пароль", "нет доступа"],
        "billing": ["оплата", "счет", "тариф", "спис"],
        "bug": ["ошибка", "не работает", "падает", "недоступен"]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "other"

def get_priority(text, category):
    text = normalize_text(text)

    high_keywords = ["срочно", "критично", "недоступен всем"]

    for keyword in high_keywords:
        if keyword in text:
            return "high"

    if category in ("access", "bug"):
        return "medium"

    return "low"

def route_request(request):
    category = get_category(request["text"])
    priority = get_priority(request["text"], category)

    return {
        "id": request["id"],
        "category": category,
        "priority": priority
    }

def route_requests(requests):
    result = []

    for request in requests:
        result.append(route_request(request))

    return result


