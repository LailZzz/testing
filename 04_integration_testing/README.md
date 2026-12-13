# Лабораторна робота: інтеграційне тестування

Flask-застосунок зберігає завдання в SQLite та експортує їх у JSON.

## Встановлення та запуск
    pip install flask pytest
    python -m pytest -v

## Результат

```text
platform win32 -- Python 3.13.11, pytest-9.2.0
collected 8 items

test_app.py::test_create_task PASSED
test_app.py::test_get_tasks PASSED
test_app.py::test_create_task_requires_title PASSED
test_app.py::test_export_empty_list PASSED
test_app.py::test_corrupted_json_is_overwritten PASSED
test_app.py::test_two_tasks_order_in_database PASSED
test_app.py::test_delete_task PASSED
test_app.py::test_delete_missing_task PASSED

============================== 8 passed in 0.40s ==============================
```

## Які компоненти взаємодіють
| Тест | Компоненти | Що перевіряється |
|---|---|---|
| test_create_task | HTTP, SQLite, JSON | статус 201, відповідь, запис у базі та файлі |
| test_get_tasks | HTTP, SQLite | статус 200, порядок у відповіді |
| test_create_task_requires_title | HTTP, файлова система | статус 400 без поля title, файл не створено |
| test_export_empty_list | export_tasks, SQLite, JSON, HTTP | порожній список |
| test_corrupted_json_is_overwritten | HTTP, SQLite, JSON | пошкоджений файл перезаписується коректними даними |
| test_two_tasks_order_in_database | HTTP, SQLite | порядок двох записів |
| test_delete_task | HTTP, SQLite, JSON | статус 204, видалення з бази та файла |
| test_delete_missing_task | HTTP, SQLite | статус 404 |

## Приклади перевірок
    assert response.status_code == 201                        # HTTP
    assert row == ("Вивчити pytest",)                         # SQLite
    assert json.loads(export_path.read_text(encoding="utf-8"))  # JSON

Кожен тест використовує окрему тимчасову папку tmp_path, тому робочі дані не змінюються.
Юніт-тест перевіряє одну функцію ізольовано, інтеграційний тест — спільну роботу компонентів, системний — програму так, як її використовує користувач.

Повний звіт: [REPORT.md](REPORT.md).
