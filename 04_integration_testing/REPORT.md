# Звіт до лабораторної роботи 4

**Студент:** Муханов Володимир Сергійович, група КН-42

**Тема:** Інтеграційне тестування

**Мета:** перевірити спільну роботу HTTP-маршрутів Flask-застосунку, SQLite-бази даних та JSON-файлу.

## Виконання роботи

### Застосунок

У `app.py` реалізовано Flask-застосунок для керування завданнями:

- `init_db` створює таблицю `tasks` у SQLite;
- `POST /tasks` перевіряє назву завдання, записує її в базу та експортує дані у JSON;
- `GET /tasks` повертає завдання з бази у стабільному порядку;
- `DELETE /tasks/<id>` видаляє завдання з бази та оновлює JSON-файл;
- `export_tasks` формує JSON зі збережених записів.

### Інтеграційні перевірки

Тести використовують Flask test client і для кожного сценарію створюють тимчасову базу та файл через `tmp_path`. Справжній сервер не запускається, а дані користувача не змінюються.

| Тест | Взаємодія компонентів | Перевірка |
|---|---|---|
| `test_create_task` | HTTP, SQLite, JSON | Статус 201, відповідь, запис у базі та експорт |
| `test_get_tasks` | HTTP, SQLite | Статус 200 і порядок у відповіді |
| `test_create_task_requires_title` | HTTP, файлова система | Статус 400, файл експорту не створений |
| `test_export_empty_list` | функція експорту, SQLite, JSON, HTTP | Порожній експорт і порожня відповідь |
| `test_corrupted_json_is_overwritten` | HTTP, SQLite, JSON | Пошкоджений файл замінюється коректним JSON |
| `test_two_tasks_order_in_database` | HTTP, SQLite | Два записи зберігають очікуваний порядок та ID |
| `test_delete_task` | HTTP, SQLite, JSON | Статус 204, запис видалений, експорт оновлений |
| `test_delete_missing_task` | HTTP, SQLite | Для відсутнього запису повертається 404 |

Наприклад, інтеграційний тест створення перевіряє всі рівні результату: `response.status_code == 201`, рядок у SQLite та вміст JSON-файлу. Це відрізняється від юніт-тесту окремої функції: сценарій проходить через межі компонентів і перевіряє, що вони працюють разом.

### Запуск і результат

Встановлення залежностей і запуск тестів:

```powershell
python -m pip install flask pytest
python -m pytest -v
```

Результат запуску на Python 3.13.11 і pytest 9.2.0:

```text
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

## Висновок

Інтеграційні тести підтвердили, що Flask-маршрути, SQLite і JSON-експорт узгоджено виконують основні сценарії створення, читання та видалення завдань, а також обробляють некоректні дані й відсутні записи. Усі 8 тестів пройшли.

**Посилання на роботу:** https://github.com/LailZzz/testing/tree/main/04_integration_testing
