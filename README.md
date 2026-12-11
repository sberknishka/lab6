# Unit Testing Lab

Лабораторная работа №6 по модульному тестированию (`pytest`, `pytest-cov`, GitHub Actions CI).

## Структура проекта

```text
unit-testing-lab/
├── .github/workflows/tests.yml
├── src/
│   ├── __init__.py
│   └── inventory.py
├── tests/
│   ├── __init__.py
│   └── test_inventory.py
├── .coveragerc
├── .gitignore
├── pytest.ini
├── requirements.txt
├── README.md
└── REPORT.md
```

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
pytest --cov=src --cov-report=term-missing
```

## Отчёт о покрытии

Команда генерации HTML- и консольного отчёта:

```bash
pytest --cov=src --cov-report=term-missing --cov-report=html --cov-fail-under=85
```

Текущий результат:
- Всего тестов: **33 passed**
- Покрытие по строкам (`src/inventory.py`): **100%** (50/50)
- Покрытие по ветвям (`branch = True`): **100%** (24/24)
- Непокрытых строк и ветвей нет (`Missing = 0`).

HTML-отчёт генерируется в `htmlcov/index.html` (исключён из репозитория через `.gitignore`). В CI (`.github/workflows/tests.yml`) автоматически запускаются тесты с проверкой `--cov-fail-under=85` и сохраняется артефакт `coverage.xml`.
