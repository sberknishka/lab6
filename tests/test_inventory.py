import pytest

from src.inventory import (
    Inventory,
    Item,
    OutOfStockError,
    UnknownItemError,
)


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    return inv


@pytest.fixture
def stocked_inventory():
    inv = Inventory()
    inv.add(Item("pear", 12.5), quantity=3)
    inv.add(Item("apple", 10.0), quantity=5)
    inv.add(Item("banana", 7.25), quantity=6)
    inv.add(Item("orange", 15.0), quantity=1)
    return inv


# --- Item ---


def test_item_valid_creation_sets_fields():
    item = Item("apple", 10.5, 3)
    assert item.name == "apple"
    assert item.price == pytest.approx(10.5)
    assert item.quantity == 3


def test_item_zero_price_and_quantity_allowed():
    item = Item("sample", 0.0, 0)
    assert item.price == pytest.approx(0.0)
    assert item.quantity == 0


@pytest.mark.parametrize(
    "name, price, quantity",
    [
        ("", 10.0, 1),
        ("apple", -0.01, 1),
        ("apple", 10.0, -1),
    ],
)
def test_item_invalid_args_raises_value_error(name, price, quantity):
    with pytest.raises(ValueError):
        Item(name, price, quantity)


# --- Inventory.add ---


def test_add_new_item_stores_with_given_quantity():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=1)
    found = inv.find("apple")
    assert found.quantity == 1


def test_add_existing_item_increases_quantity(inventory):
    inventory.add(Item("apple", 10.0), quantity=4)
    assert inventory.find("apple").quantity == 14


def test_add_default_quantity_adds_one():
    inv = Inventory()
    inv.add(Item("pear", 5.0))
    assert inv.find("pear").quantity == 1


@pytest.mark.parametrize("quantity", [0, -1, -10])
def test_add_non_positive_quantity_raises_value_error(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.add(Item("banana", 5.0), quantity=quantity)


# --- Inventory.remove ---


def test_remove_partial_quantity_decreases_stock(inventory):
    inventory.remove("apple", quantity=3)
    assert inventory.find("apple").quantity == 7


def test_remove_exact_quantity_deletes_item(inventory):
    inventory.remove("apple", quantity=10)
    with pytest.raises(UnknownItemError):
        inventory.find("apple")


def test_remove_default_quantity_decreases_by_one(inventory):
    inventory.remove("apple")
    assert inventory.find("apple").quantity == 9


def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove("banana")


def test_remove_more_than_available_raises_out_of_stock(inventory):
    with pytest.raises(OutOfStockError):
        inventory.remove("apple", quantity=11)


@pytest.mark.parametrize("quantity", [0, -1, -5])
def test_remove_non_positive_quantity_raises_value_error(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.remove("apple", quantity=quantity)


# --- Inventory.find ---


def test_find_existing_item_returns_item(inventory):
    item = inventory.find("apple")
    assert item.name == "apple"
    assert item.price == pytest.approx(10.0)


def test_find_unknown_item_raises_unknown_item_error(inventory):
    with pytest.raises(UnknownItemError):
        inventory.find("missing")


# --- Inventory.total_value ---


def test_total_value_empty_inventory_returns_zero():
    inv = Inventory()
    assert inv.total_value() == pytest.approx(0.0)


def test_total_value_multiple_items_returns_rounded_sum(stocked_inventory):
    # 3*12.5 + 5*10.0 + 6*7.25 + 1*15.0 = 37.5 + 50.0 + 43.5 + 15.0 = 146.0
    assert stocked_inventory.total_value() == pytest.approx(146.0)


def test_total_value_fractional_prices_rounds_to_two_decimals():
    inv = Inventory()
    inv.add(Item("gum", 0.1), quantity=1)
    inv.add(Item("candy", 0.2), quantity=1)
    assert inv.total_value() == pytest.approx(0.3)


# --- Inventory.low_stock ---


def test_low_stock_default_threshold_returns_sorted_items(stocked_inventory):
    # threshold=5 includes orange(1), pear(3), apple(5); excludes banana(6)
    assert stocked_inventory.low_stock() == ["apple", "orange", "pear"]


def test_low_stock_explicit_threshold_filters_correctly(stocked_inventory):
    assert stocked_inventory.low_stock(threshold=1) == ["orange"]


def test_low_stock_zero_threshold_returns_empty_list(stocked_inventory):
    assert stocked_inventory.low_stock(threshold=0) == []


def test_low_stock_negative_threshold_raises_value_error(inventory):
    with pytest.raises(ValueError):
        inventory.low_stock(threshold=-1)


# --- Inventory.apply_discount ---


@pytest.mark.parametrize(
    "percent, expected",
    [
        (0, 100.0),
        (10, 90.0),
        (100, 0.0),
    ],
)
def test_apply_discount_valid_percent(inventory, percent, expected):
    assert inventory.apply_discount(percent) == pytest.approx(expected)


def test_apply_discount_fractional_percent_rounds_to_two_decimals():
    inv = Inventory()
    inv.add(Item("book", 99.99), quantity=1)
    assert inv.apply_discount(15) == pytest.approx(84.99)


@pytest.mark.parametrize("percent", [-0.1, -10, 100.1, 150])
def test_apply_discount_invalid_percent_raises_value_error(inventory, percent):
    with pytest.raises(ValueError):
        inventory.apply_discount(percent)
