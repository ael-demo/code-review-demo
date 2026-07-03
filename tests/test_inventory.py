from src.inventory import add_item, calculate_total, find_item


def test_add_and_total():
    cart = []
    add_item(cart, {"name": "apple", "price": 1.50})
    add_item(cart, {"name": "bread", "price": 3.00})
    assert calculate_total(cart) == 4.50


def test_find_item():
    cart = [{"name": "apple", "price": 1.50}]
    assert find_item(cart, "apple")["price"] == 1.50
    assert find_item(cart, "milk") is None
