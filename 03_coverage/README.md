# Лабораторна робота: покриття коду (coverage)

Тестується клас `Figure` з `app.py`.

## Встановлення
    pip install coverage pytest pytest-cov

## 1. Покриття до: тільки тест трикутника
    python -m coverage erase
    python -m coverage run -m unittest test_unittest.TestFigure.test_triangle_has_three_angles
    python -m coverage report -m

Результат:

```text
Ran 1 test in 0.001s
OK
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      14      2      4      2    78%   13, 16
----------------------------------------------------
TOTAL       14      2      4      2    78%
```

Не виконуються `return 4` (рядок 13) та `return 0` (рядок 16), бо тест не перевіряє квадрат, прямокутник і невідомий тип.

## 2. Покриття після: unittest
    python -m coverage erase
    python -m coverage run -m unittest test_unittest
    python -m coverage report -m

```text
Ran 6 tests in 0.002s
OK
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      14      0      4      0   100%
----------------------------------------------------
TOTAL       14      0      4      0   100%
```

## 3. Покриття після: pytest
    python -m coverage erase
    python -m coverage run -m pytest test_app.py
    python -m coverage report -m

```text
test_app.py .....                                                        [100%]
5 passed in 0.09s
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      14      0      4      0   100%
----------------------------------------------------
TOTAL       14      0      4      0   100%
```

## 4. Мінімальний поріг 90%
    python -m pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90

```text
12 passed in 0.13s
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      14      0      4      0   100%
----------------------------------------------------
TOTAL       14      0      4      0   100%
Required test coverage of 90% reached. Total coverage: 100.00%
```

## 5. Тест без assert
    python -m coverage erase
    python -m coverage run -m pytest test_no_assert.py
    python -m coverage report -m

```text
test_no_assert.py .                                                       [100%]
1 passed in 0.07s
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      14      2      4      2    78%   13, 16
----------------------------------------------------
TOTAL       14      2      4      2    78%
```

Такий тест збільшує покриття, але не помітить, якщо замість 3 повернеться 5.
Тест `assert Figure("трикутник", 1).get_angles == 3` гарантує правильний результат для трикутника.

## Покриття рядків і розгалужень
Покриття рядків показує, чи виконався рядок хоча б раз. Покриття розгалужень показує, чи пройдено обидва напрямки кожної умови (`True` і `False`).

100% покриття не означає відсутності помилок: рядок може виконатися без перевірки результату, а деякі вхідні значення можуть бути не перевірені. Наприклад, тести не перевіряють від'ємну довжину чи нечислове значення.

## pragma: no cover
Використано тільки для точки входу `if __name__ == "__main__":`. Це демонстраційний запуск без логіки класу, тому його виключення не приховує неперевірену поведінку. Без позначки рядок із `print` потрапив би у звіт як непокритий.

## HTML та XML звіти
Виконати після пункту 3 або 4:

    python -m coverage html
    python -m coverage xml

HTML (`htmlcov/index.html`) призначений для людини: у браузері видно підсвічені рядки. XML (`coverage.xml`) призначений для CI-систем і сервісів аналізу покриття.

![Скріншот HTML-звіту покриття](coverage_report.png)

## CI
Файл `.github/workflows/coverage.yml` запускає тести на кожен push, падає при покритті нижче 90% і зберігає `coverage.xml` як артефакт.

Локальний запуск команди з CI пройшов: 12 тестів, покриття `app.py` — 100%, поріг 90% виконано. Віддалений GitHub Actions запуск у цій роботі не запускався; після push його звіт має показати ті самі тести та покриття.
