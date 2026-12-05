# DC1 · Decorator · easy: a coffee order (Python)
# Run: python3 dc1_coffee.py        (Python 3.8 or newer, nothing to install)

class Coffee:
    """Every drink has the same two methods: cost() in so'm, and description()."""

    def cost(self):
        return 12000

    def description(self):
        return "coffee"


class Milk:
    """An example decorator. It has the SAME two methods, and it wraps another
    drink: it asks the inner drink first, then adds its own part."""

    def __init__(self, inner):
        self.inner = inner

    def cost(self):
        return self.inner.cost() + 3000

    def description(self):
        return self.inner.description() + " + milk"


def price_legacy(milk=False, syrup=False, shot=False):
    price = 12000
    if milk:
        price += 3000
    if syrup:
        price += 4000
    if shot:
        price += 5000
    return price


class Syrup:
    """4 000 so'm and " + syrup". Copy the shape of Milk."""

    def __init__(self, inner):
        self.inner = inner

    def cost(self):
        # TODO 1
        return self.inner.cost() + 4000

    def description(self):
        # TODO 1
        return self.inner.description() + " + syrup"


class ExtraShot:
    """5 000 so'm and " + extra shot"."""

    def __init__(self, inner):
        self.inner = inner

    def cost(self):
        # TODO 2
        return self.inner.cost() + 5000

    def description(self):
        # TODO 2
        return self.inner.description() + " + extra shot"


EXTRAS = {"milk": Milk, "syrup": Syrup, "shot": ExtraShot}  # given


def order(extras):
    """Build a drink from a list of extras, in order: ["milk", "shot"] means
    ExtraShot(Milk(Coffee()))."""
    # TODO 3
    drink = Coffee()
    for name in extras:
        drink = EXTRAS[name](drink)
    return drink


class HappyHour:
    """STRETCH: happy hour. Half the price of the inner drink (use //), and
    " (happy hour)" at the end of the description."""

    def __init__(self, inner):
        self.inner = inner

    def cost(self):
        # STRETCH
        return self.inner.cost() // 2

    def description(self):
        # STRETCH
        return self.inner.description() + " (happy hour)"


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
        d = Syrup(Coffee())
        eq(16000, d.cost())
        eq("coffee + syrup", d.description())
    check("1. Syrup adds 4 000 and its name", False, t1)

    def t2():
        d = ExtraShot(Coffee())
        eq(17000, d.cost())
        eq("coffee + extra shot", d.description())
    check("2. ExtraShot adds 5 000 and its name", False, t2)

    def t3():
        d = ExtraShot(Syrup(Milk(Coffee())))
        eq(24000, d.cost())
        eq("coffee + milk + syrup + extra shot", d.description())
    check("3. decorators stack: milk, syrup, extra shot", False, t3)

    def t4():
        d = Syrup(Syrup(Coffee()))
        eq(20000, d.cost())
        eq("coffee + syrup + syrup", d.description())
    check("4. two syrups: today's code can't do this", False, t4)

    def t5():
        d = order(["milk", "shot"])
        eq(20000, d.cost())
        eq("coffee + milk + extra shot", d.description())
        eq(price_legacy(milk=True, shot=True), d.cost())
        eq("coffee", order([]).description())
    check("5. order() builds the drink from a list", False, t5)

    def t6():
        d = HappyHour(Milk(Coffee()))
        eq(7500, d.cost())
        eq("coffee + milk (happy hour)", d.description())
    check("6. stretch: HappyHour", True, t6)
    summary()


if __name__ == "__main__":
    run()
