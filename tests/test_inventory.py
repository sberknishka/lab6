import pytest

from src.inventory import (
    Inventory,
    Item,
    OutOfStockError,
    UnknownItemError,
)


@pytest.fixture
def empty_inventory():
    return Inventory()


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    return inv


@pytest.fixture
def multi_inventory():
    inv = Inventory()
    inv.add(Item("zebra_pen", 2.55), quantity=5)
    inv.add(Item("apple", 1.2), quantity=3)
    inv.add(Item("milk", 3.4), quantity=6)
    return inv


# --- Item ---


#def test_item_valid_boundary_zero_values_succeeds():
    #item = Item("free_sample", price=0.0, quantity=0)
    #assert item.name == "free_sample"
    #assert item.price == pytest.approx(0.0)
    #assert item.quantity == 0


#def test_item_empty_name_raises_value_error():
    #with pytest.raises(ValueError, match="name"):
        #Item("", price=10.0)


#@pytest.mark.parametrize("price", [-0.01, -10.0])
#def test_item_negative_price_raises_value_error(price):
    #with pytest.raises(ValueError, match="price"):
       # Item("apple", price=price)


#def test_item_negative_quantity_raises_value_error():
    #with pytest.raises(ValueError, match="quantity"):
        #Item("apple", price=10.0, quantity=-1)


# --- Inventory.add ---


#def test_add_new_item_stores_with_quantity(empty_inventory):
    #empty_inventory.add(Item("bread", 2.5), quantity=1)
    #found = empty_inventory.find("bread")
    #assert found.quantity == 1
    #assert found.price == pytest.approx(2.5)


#def test_add_existing_item_increases_quantity(inventory):
    #inventory.add(Item("apple", 10.0), quantity=5)
    #assert inventory.find("apple").quantity == 15


#@pytest.mark.parametrize("quantity", [0, -1, -5])
#def test_add_non_positive_quantity_raises_value_error(empty_inventory, quantity):
    #with pytest.raises(ValueError, match="positive"):
        #empty_inventory.add(Item("apple", 10.0), quantity=quantity)


# --- Inventory.remove ---


#def test_remove_partial_quantity_decreases_stock(inventory):
    #inventory.remove("apple", quantity=4)
    #assert inventory.find("apple").quantity == 6


#def test_remove_exact_quantity_deletes_item(inventory):
    #inventory.remove("apple", quantity=10)
    #with pytest.raises(UnknownItemError):
        #inventory.find("apple")


def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove("banana")


@pytest.mark.parametrize("quantity", [0, -1])
def test_remove_non_positive_quantity_raises_value_error(inventory, quantity):
    with pytest.raises(ValueError, match="positive"):
        inventory.remove("apple", quantity=quantity)


def test_remove_more_than_available_raises_out_of_stock(inventory):
    with pytest.raises(OutOfStockError):
        inventory.remove("apple", quantity=11)


# --- Inventory.find ---


def test_find_existing_item_returns_item(inventory):
    item = inventory.find("apple")
    assert item.name == "apple"
    assert item.price == pytest.approx(10.0)


def test_find_missing_item_raises_unknown_item_error(empty_inventory):
    with pytest.raises(UnknownItemError):
        empty_inventory.find("missing")


# --- Inventory.total_value ---


def test_total_value_empty_inventory_returns_zero(empty_inventory):
    assert empty_inventory.total_value() == pytest.approx(0.0)


def test_total_value_multiple_items_returns_rounded_sum(multi_inventory):
    # 5 * 2.55 + 3 * 1.2 + 6 * 3.4 = 12.75 + 3.6 + 20.4 = 36.75
    assert multi_inventory.total_value() == pytest.approx(36.75)


# --- Inventory.low_stock ---


def test_low_stock_default_threshold_includes_five_and_sorts(multi_inventory):
    # apple=3 (<=5), zebra_pen=5 (<=5), milk=6 (>5)
    assert multi_inventory.low_stock() == ["apple", "zebra_pen"]


def test_low_stock_explicit_threshold_filters_correctly(multi_inventory):
    assert multi_inventory.low_stock(threshold=3) == ["apple"]


def test_low_stock_zero_threshold_returns_empty_for_positive_stocks(multi_inventory):
    assert multi_inventory.low_stock(threshold=0) == []


def test_low_stock_negative_threshold_raises_value_error(multi_inventory):
    with pytest.raises(ValueError, match="threshold"):
        multi_inventory.low_stock(threshold=-1)


# --- Inventory.apply_discount ---


@pytest.mark.parametrize(
    "percent, expected",
    [
        (0, 100.0),
        (10, 90.0),
        (33.33, 66.67),
        (100, 0.0),
    ],
)
def test_apply_discount_valid_percent(inventory, percent, expected):
    assert inventory.apply_discount(percent) == pytest.approx(expected)


@pytest.mark.parametrize("percent", [-0.1, -10, 100.1, 150])
def test_apply_discount_out_of_range_raises_value_error(inventory, percent):
    with pytest.raises(ValueError, match="0..100"):
        inventory.apply_discount(percent)


def test_apply_discount_empty_inventory_returns_zero(empty_inventory):
    assert empty_inventory.apply_discount(25) == pytest.approx(0.0)
