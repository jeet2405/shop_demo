class Cart:
    def __init__(self):
        self.items = {}  # name -> (price, qty)

    def add(self, name, price, qty=1):
        if price < 0:
            raise ValueError("price must be >= 0")
        if qty <= 0:
            raise ValueError("qty must be > 0")
        old_price, old_qty = self.items.get(name, (price, 0))
        self.items[name] = (price, old_qty + qty)

    def remove(self, name):
        if name not in self.items:
            raise KeyError(name)
        del self.items[name]

    def total(self, discount=0.0):
        if not 0 <= discount <= 1:
            raise ValueError("discount must be between 0 and 1")
        subtotal = sum(p * q for p, q in self.items.values())
        return round(subtotal * (1 - discount), 2)
