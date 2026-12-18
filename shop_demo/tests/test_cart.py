import pytest

def test_total(cart):
    assert cart.total() == 4.25

def test_add_same_item_increases_qty(cart):
    cart.add("apple", 0.5, 2)
    assert cart.items["apple"][1] == 6

def test_remove(cart):
    cart.remove("bread")
    assert "bread" not in cart.items

def test_remove_missing_raises(cart):
    with pytest.raises(KeyError):
        cart.remove("milk")

@pytest.mark.parametrize("discount,expected", [(0, 4.25), (0.1, 3.83), (1, 0)])
def test_discount(cart, discount, expected):
    assert cart.total(discount) == expected

@pytest.mark.parametrize("price,qty", [(-1, 1), (1, 0), (1, -3)])
def test_add_invalid(cart, price, qty):
    with pytest.raises(ValueError):
        cart.add("x", price, qty)

def test_bad_discount(cart):
    with pytest.raises(ValueError):
        cart.total(1.5)
