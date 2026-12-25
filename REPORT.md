# Отчёт по лабораторной работе №6: «Модульное тестирование»

- **ФИО:** `<указать ФИО>`
- **Группа:** `<указать группу>`
- **Тема:** Модульное тестирование. Написание, запуск тестов и измерение покрытия.
- **Репозиторий:** https://github.com/sberknishka/lab6

---

## Шаг 2. Анализ модуля `src/inventory.py`

### Публичные классы, методы и исключения

- `OutOfStockError`, `UnknownItemError` — пользовательские исключения.
- `Item(name: str, price: float, quantity: int = 0)`:
  - Валидные входы: непустое `name`, `price >= 0`, `quantity >= 0`.
  - Граничные входы: `price = 0.0`, `quantity = 0`.
  - Невалидные входы (`ValueError`): пустое `name`, `price < 0`, `quantity < 0`.
  - Ветвления: `if not self.name`, `if self.price < 0`, `if self.quantity < 0`.
- `Inventory.add(item: Item, quantity: int = 1) -> None`:
  - Валидные входы: `Item`, `quantity > 0` (новая и существующая позиция).
  - Граничные входы: `quantity = 1`, `quantity = 0`.
  - Невалидные входы (`ValueError`): `quantity <= 0`.
  - Ветвления: `if quantity <= 0`, `if item.name in self._items` / `else`.
- `Inventory.remove(name: str, quantity: int = 1) -> None`:
  - Валидные входы: существующее имя, `1 <= quantity <= item.quantity`.
  - Граничные входы: `quantity = 1`, `quantity = item.quantity` (удаление позиции), `quantity = 0`.
  - Невалидные входы: `quantity <= 0` (`ValueError`), отсутствует `name` (`UnknownItemError`), `item.quantity < quantity` (`OutOfStockError`).
  - Ветвления: `if quantity <= 0`, `if name not in self._items`, `if item.quantity < quantity`, `if item.quantity == 0`.
- `Inventory.find(name: str) -> Item`:
  - Валидные входы: существующее имя.
  - Невалидные входы: отсутствующее имя (`UnknownItemError`).
  - Ветвления: `if name not in self._items`.
- `Inventory.total_value() -> float`:
  - Валидные входы: пустой склад, несколько позиций, дробные цены.
  - Граничный вход: пустой склад (`0.0`).
- `Inventory.low_stock(threshold: int = 5) -> list[str]`:
  - Валидные входы: `threshold >= 0`, дефолтный порог `5`.
  - Граничные входы: `threshold = 0`, `threshold = 5`, `item.quantity == threshold` и `item.quantity == threshold + 1`.
  - Невалидные входы (`ValueError`): `threshold < 0`.
  - Ветвления: `if threshold < 0`, условие фильтрации `i.quantity <= threshold`.
- `Inventory.apply_discount(percent: float) -> float`:
  - Валидные входы: `0 <= percent <= 100`.
  - Граничные входы: `percent = 0`, `percent = 100`.
  - Невалидные входы (`ValueError`): `percent < 0` или `percent > 100`.
  - Ветвления: `if not 0 <= percent <= 100`.

### Чек-лист проверок (18 пунктов)

1. Создание `Item` с корректными полями сохраняет `name`, `price`, `quantity`.
2. Создание `Item` с `price = 0` и `quantity = 0` разрешено.
3. Создание `Item` с пустым `name`, отрицательным `price` или отрицательным `quantity` выбрасывает `ValueError`.
4. `add` новой позиции с заданным `quantity` сохраняет её на складе.
5. `add` существующей позиции увеличивает её `quantity`.
6. `add` без указания `quantity` добавляет `1`.
7. `add` с `quantity <= 0` (`0`, `-1`, `-10`) выбрасывает `ValueError`.
8. `remove` части количества уменьшает остаток, позиция остаётся на складе.
9. `remove` всего доступного количества удаляет позицию со склада (`find` выбрасывает `UnknownItemError`).
10. `remove` без указания `quantity` списывает `1`.
11. `remove` отсутствующей позиции выбрасывает `UnknownItemError`.
12. `remove` большего количества, чем есть на складе, выбрасывает `OutOfStockError`.
13. `remove` с `quantity <= 0` (`0`, `-1`, `-5`) выбрасывает `ValueError`.
14. `find` существующей позиции возвращает объект `Item`, отсутствующей — выбрасывает `UnknownItemError`.
15. `total_value` на пустом складе возвращает `0.0`, на заполненном — сумму с округлением до 2 знаков.
16. `low_stock` с дефолтным порогом `5` включает позиции с `quantity <= 5`, исключает `quantity > 5` и сортирует по имени; `threshold = 0` возвращает `[]`; `threshold < 0` выбрасывает `ValueError`.
17. `apply_discount` корректно работает на границах `0` и `100`, на промежуточных и дробных значениях (округление до 2 знаков).
18. `apply_discount` при `percent < 0` или `percent > 100` выбрасывает `ValueError`.

---

## Код тестов

Тесты находятся в файле [`tests/test_inventory.py`](tests/test_inventory.py) (36 тестовых запусков, включая параметризованные кейсы).

---

## Результаты запуска и покрытия

- Запуск `pytest -v`: **36 passed in 0.37s** (вставить скриншот).
- Консольный отчёт `pytest --cov=src --cov-report=term-missing`: (вставить скриншот).
- HTML-отчёт `htmlcov/index.html`: **100% (50/50 строк, 24/24 ветвей)** (вставить скриншот).

```text
Name               Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------
src\__init__.py        0      0      0      0   100%
src\inventory.py      50      0     24      0   100%
--------------------------------------------------------------
TOTAL                 50      0     24      0   100%
Required test coverage of 85% reached. Total coverage: 100.00%
```

---

## Шаг 7. Анализ результатов

1. **Какой процент покрытия достигнут (строки / ветви)?**
   100% по строкам (50/50) и 100% по ветвям (24/24).
2. **Какие строки не покрыты и почему?**
   Непокрытых строк и частично покрытых ветвей нет.
3. **Какие тесты оказались наиболее ценными?**
   Тесты ветвления `Inventory.remove` (удаление позиции при обнулении остатка и выброс `OutOfStockError`), ветвления `Inventory.add` (новая vs существующая позиция), а также граничные проверки `low_stock(threshold=5)` и `apply_discount(0 / 100 / -0.1 / 100.1)`.
4. **Какие дефекты модуля обнаружены?**
   Явных дефектов, приводящих к падению тестов, не обнаружено; маркер `xfail` не потребовался.
5. **Почему 100% покрытие не гарантирует отсутствие дефектов?**
   Покрытие лишь подтверждает, что строка/ветвь была выполнена, но не проверяет все возможные комбинации данных и бизнес-логику. Пример из модуля: при добавлении уже существующей позиции `add(Item("apple", 20.0), quantity=2)` цена существующего товара не обновляется и не проверяется на конфликт — несмотря на 100% покрытие, такое поведение может оказаться неожиданным дефектом.

---

## Выводы

В ходе работы изучен модуль складского учёта `src/inventory.py`, написан набор из 36 модульных тестовых проверок с использованием `pytest` (`@pytest.fixture`, `@pytest.mark.parametrize`, `pytest.raises`, `pytest.approx`), настроено измерение покрытия строк и ветвей через `pytest-cov` (порог 85%, достигнуто 100%), сгенерированы консольный, XML и HTML отчёты. Также настроен CI-workflow для GitHub Actions.
