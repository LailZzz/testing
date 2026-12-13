# Лабораторна робота: GitHub Actions

## Workflow
- `python-app.yml`: запускається на push та pull request, виконує `app.py`, інтеграційні тести, створює звіт покриття та завантажує його в Codecov за наявності секрету.
- `manual.yml`: ручний запуск із параметром `name` та запуск за розкладом `30 14 * * 5` (щоп'ятниці о 14:30 UTC).
- `coverage.yml`: окремий CI workflow лабораторної 3; також запускається на push та pull request.

## Завдання та умови
`name_two` виконується після `name_one` і тільки при ручному запуску.
Крок `Send greeting` пропускається, якщо залишити ім'я `Executer`, і виконується, якщо ввести інше.
Перевірено ручний запуск із `Executer`: перше завдання пройшло, привітання пропущено, друге завдання успішне.
Крок Codecov пропускається, якщо у налаштуваннях репозиторію не створено секрет `CODECOV_TOKEN`; інші кроки CI від нього не залежать.

## Запуски GitHub Actions
- [Усі запуски](https://github.com/LailZzz/testing/actions)
- [Python application](https://github.com/LailZzz/testing/actions/workflows/python-app.yml)
- [Manual workflow](https://github.com/LailZzz/testing/actions/workflows/manual.yml)
- [Coverage](https://github.com/LailZzz/testing/actions/workflows/coverage.yml)

## Локальна перевірка
`python 03_coverage/app.py` надрукувала `3`; усі 8 інтеграційних тестів пройшли; команда `coverage run -m unittest -v` виконала 6 тестів і створила `coverage.xml`.

Детальний звіт: [REPORT.md](REPORT.md).
