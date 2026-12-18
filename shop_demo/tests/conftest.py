import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "src"))
import pytest
from shop.cart import Cart

@pytest.fixture
def cart():
    c = Cart()
    c.add("apple", 0.5, 4)
    c.add("bread", 2.25)
    return c
