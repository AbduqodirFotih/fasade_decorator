# FC2 · Facade · easy: an online shop's checkout (Python)
# Run: python3 fc2_shop.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.

# ======================= GIVEN: do NOT edit =============================
# Three parts of an online shop.
PRICES = {"book": 90000, "pen": 5000}


class Inventory:
    def __init__(self):
        self.stock = {"book": 2, "pen": 0}

    def reserve(self, item):
        """True, or False when none are left."""
        if self.stock.get(item, 0) <= 0:
            return False
        self.stock[item] -= 1
        return True

    def release(self, item):
        self.stock[item] += 1


class Payments:
    def __init__(self):
        self.charged = []
        self.refunded = []

    def charge(self, card, amount):
        """The test card "0000" is always declined."""
        if card == "0000":
            return False
        self.charged.append(amount)
        return True

    def refund(self, amount):
        self.refunded.append(amount)


class Delivery:
    def __init__(self):
        self.parcels = []

    def ship(self, item, address):
        """Returns a tracking code."""
        self.parcels.append(f"{item} to {address}")
        return f"TRACK-{len(self.parcels)}"


# ======================= TODAY'S CODE (works, but look at it) ===========
# The website and the mobile app each run the checkout steps themselves.
# The app's copy forgot to put the item back when the card is declined.
def app_checkout_legacy(inventory, payments, delivery, item, card, address):
    if not inventory.reserve(item):
        return "out of stock"
    if not payments.charge(card, PRICES[item]):
        return "payment declined"
    return "ordered, " + delivery.ship(item, address)


# ======================= YOUR CODE ======================================
class Shop:
    """The facade: the website and the app both just call shop.buy(...)."""

    def __init__(self):
        self.inventory = Inventory()
        self.payments = Payments()
        self.delivery = Delivery()

    def in_stock(self, item):
        """Is at least one left?"""
        # TODO 1: is self.inventory.stock.get(item, 0) more than 0?
        return self.inventory.stock.get(item, 0) > 0

    def buy(self, item, card, address):
        """The whole checkout in one call. Returns one of:
          "out of stock"       nothing is charged
          "payment declined"   the item goes back to the stock
          "ordered, TRACK-1"   with the tracking code from delivery"""
        # TODO 2: reserve fails? "out of stock".
        # charge(card, PRICES[item]) fails? release the item, then "payment declined".
        # Otherwise "ordered, " + the tracking code from self.delivery.ship(item, address).
        if not self.inventory.reserve(item):
            return "out of stock"
        if not self.payments.charge(card, PRICES[item]):
            self.inventory.release(item)
            return "payment declined"
        return "ordered, " + self.delivery.ship(item, address)

    def cancel(self, item):
        """Undo a purchase: refund the price and put the item back. Returns "cancelled"."""
        # TODO 3: refund PRICES[item], release the item, return "cancelled".
        self.payments.refund(PRICES[item])
        self.inventory.release(item)
        return "cancelled"

    def buy_all(self, items, card, address):
        """STRETCH: buy every item in the list, one by one. Returns the list of answers."""
        # STRETCH: self.buy(...) for every item; return the answers in a list.
        return [self.buy(item, card, address) for item in items]


# ======================= CHECKS: do NOT edit ============================
_counts = {"pass": 0, "fail": 0, "skip": 0}


def eq(expected, actual):
    if expected != actual:
        raise AssertionError(f"expected <{expected!r}> but got <{actual!r}>")


def same(a, b, what):
    if a is not b:
        raise AssertionError(what)


def check(name, stretch, fn):
    try:
        fn()
        _counts["pass"] += 1
        print(f"PASS  {name}")
    except NotImplementedError as e:
        if stretch:
            _counts["skip"] += 1
            print(f"SKIP  {name} (stretch not done)")
        else:
            _counts["fail"] += 1
            print(f"FAIL  {name}  -> {e}")
    except Exception as e:
        _counts["fail"] += 1
        print(f"FAIL  {name}  -> {type(e).__name__}: {e}")


def summary():
    print()
    print(f"{_counts['pass']} passed, {_counts['fail']} failed, {_counts['skip']} skipped")


def run():
    def t1():
        shop = Shop()
        eq(True, shop.in_stock("book"))
        eq(False, shop.in_stock("pen"))
    check("1. in_stock", False, t1)

    def t2():
        shop = Shop()
        eq("ordered, TRACK-1", shop.buy("book", "4242", "Chilonzor 5"))
        eq(1, shop.inventory.stock["book"])
        eq([90000], shop.payments.charged)
        eq(["book to Chilonzor 5"], shop.delivery.parcels)
    check("2. buy: reserve, charge, ship", False, t2)

    def t3():
        shop = Shop()
        eq("out of stock", shop.buy("pen", "4242", "Yunusobod 2"))
        eq([], shop.payments.charged)
        eq([], shop.delivery.parcels)
    check("3. out of stock: nobody is charged", False, t3)

    def t4():
        inv = Inventory()
        app_checkout_legacy(inv, Payments(), Delivery(), "book", "0000", "Chilonzor 5")
        eq(1, inv.stock["book"])
        shop = Shop()
        eq("payment declined", shop.buy("book", "0000", "Chilonzor 5"))
        eq(2, shop.inventory.stock["book"])
        eq([], shop.delivery.parcels)
    check("4. card declined: the book goes back (today's app loses it)", False, t4)

    def t5():
        shop = Shop()
        shop.buy("book", "4242", "Chilonzor 5")
        eq("cancelled", shop.cancel("book"))
        eq(2, shop.inventory.stock["book"])
        eq([90000], shop.payments.refunded)
    check("5. cancel: refund and put the item back", False, t5)

    def t6():
        shop = Shop()
        eq(["ordered, TRACK-1", "ordered, TRACK-2", "out of stock"],
           shop.buy_all(["book", "book", "book"], "4242", "Chilonzor 5"))
    check("6. stretch: buy_all", True, t6)
    summary()


if __name__ == "__main__":
    run()
