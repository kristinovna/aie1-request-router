
# Журнал ручного тестирования Request Router

| Сценарий | Команда | Ожидаемый результат | Фактический результат | Код завершения | Статус |
|---|---|---|---|---|---|
| Корректный JSON | `python3 src/main.py --input datasets/requests.json --output src/result.json` | Результат совпадает с `datasets/expected-results.json` по `id` | Создан `src/result.json`. Все 6 обращений совпадают с `datasets/expected-results.json` по `id`, `category` и `priority` | 0 | PASS |
| Корректный CSV | `python3 src/main.py --input datasets/requests.csv --output src/result_csv.json` | Результат совпадает с `datasets/expected-results.json` по `id` | Создан `src/result_csv.json`. Все 4 обращения совпадают с `datasets/expected-results.json` по `id`, `category` и `priority` | 0 | PASS |
| Несуществующий файл | `python3 src/main.py --input /tmp/router-file-that-does-not-exist.json --output /tmp/router-result.json` | Понятная ошибка, ненулевой код | `Ошибка: входной файл не найден`, без traceback | 1 | PASS |
| Повреждённый JSON | `python3 src/main.py --input datasets/broken.json --output src/result.json` | Понятная ошибка JSON, ненулевой код | `Ошибка: некорректный JSON`, без traceback | 1 | PASS |
| Отсутствует обязательное поле | `python3 src/main.py --input datasets/missing-field.json --output src/result.json` | Ошибка обязательного поля, ненулевой код | `Ошибка: Обращение должно содержать id и text`, без traceback | 1 | PASS |


