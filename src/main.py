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

