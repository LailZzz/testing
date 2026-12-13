# Звіт до лабораторної роботи 5

**Студент:** Муханов Володимир Сергійович, група КН-42

**Тема:** Автоматизація перевірок за допомогою GitHub Actions

**Мета:** створити workflow для Python-проєкту, запускати його автоматично, вручну та за розкладом, керувати кроками через параметри й показувати статус виконання.

## Виконання роботи

### Python application

У [`.github/workflows/python-app.yml`](../.github/workflows/python-app.yml) налаштовано запуск на `push` і `pull_request`. Workflow встановлює Python та залежності, запускає демонстраційний `app.py`, виконує інтеграційні тести з лабораторної 4 і генерує `03_coverage/coverage.xml` з `unittest` тестів лабораторної 3. Окремий крок завантажує звіт у Codecov, якщо в репозиторії налаштовано секрет `CODECOV_TOKEN`.

### Ручний запуск, параметр і умова

У [`.github/workflows/manual.yml`](../.github/workflows/manual.yml) додано `workflow_dispatch` з текстовим параметром `name` і значенням за замовчуванням `Executer`. Крок привітання виконується, якщо вказане інше ім'я. Workflow містить два jobs: `name_two` залежить від `name_one` і запускається лише для ручної події.

Той самий workflow має розклад `30 14 * * 5`: запуск щоп'ятниці о 14:30 UTC. У локальному часовому поясі Києва це 16:30 взимку та 17:30 влітку.

### Запуск коду та покриття

Команди, відповідні крокам Python application, виконано локально на Python 3.13.11:

```text
python 03_coverage/app.py
3

python -m pytest -v  # у 04_integration_testing
8 passed

coverage run -m unittest -v  # у 03_coverage
Ran 6 tests
OK
Wrote XML report to coverage.xml
```

Workflow виконує ті самі перевірки на GitHub-hosted runner з Python 3.12. Три workflow мають окремі статус-бейджі у [README](README.md), а їхні сторінки запусків доступні у вкладці [Actions](https://github.com/LailZzz/testing/actions).

### Codecov

Звіт генерується локально в `03_coverage/coverage.xml`. Для завантаження його в Codecov потрібно додати репозиторний секрет `CODECOV_TOKEN` у Settings → Secrets and variables → Actions. Якщо секрету немає, крок upload пропускається, а решта Python application проходить звичайним чином.

## Висновок

Налаштовано окремі workflow для автоматичної перевірки Python-коду та ручного/запланованого запуску. Додано вхідний параметр, умову для кроку, послідовність двох jobs, генерацію звіту покриття й статус-бейджі. Локальні команди програми, інтеграційних тестів і `unittest` виконалися успішно.

**Посилання на роботу:** https://github.com/LailZzz/testing/tree/main/05_github_actions
