"""Simple inventory and cart utilities."""


def add_item(cart, item):
    """Add an item dict ({'name': str, 'price': float}) to the cart list."""
    cart.append(item)
    return cart


def calculate_total(cart):
    """Return the sum of all item prices in the cart."""
    total = 0.0
    for item in cart:
        total += item["price"]
    return total


def find_item(cart, name):
    """Return the first item in cart matching name, or None."""
    for item in cart:
        if item["name"] == name:
            return item
    return None
