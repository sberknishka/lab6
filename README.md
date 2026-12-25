# Unit Testing Lab

Лабораторная работа по модульному тестированию.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
pytest --cov=src --cov-report=term-missing
```

## Отчёт о покрытии

Команда генерации HTML-отчёта:

```bash
pytest --cov=src --cov-report=html
# открыть htmlcov/index.html
```

Команда проверки порога покрытия (не ниже 85%) и генерации XML-отчёта:

```bash
pytest --cov=src --cov-report=term-missing --cov-report=xml --cov-fail-under=85
```

Текущий процент покрытия: **100%** (50/50 строк, 24/24 ветвей).

```text
Name               Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------
src\__init__.py        0      0      0      0   100%
src\inventory.py      50      0     24      0   100%
--------------------------------------------------------------
TOTAL                 50      0     24      0   100%
```

Непокрытых участков нет — все строки и ветви модуля `src/inventory.py` покрыты тестами.
