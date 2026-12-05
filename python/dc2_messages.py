# DC2 · Decorator · easy: chat message filters (Python)
# Run: python3 dc2_messages.py        (Python 3.8 or newer, nothing to install)

class Plain:
    """Every message has text(). Plain is just what the user typed."""

    def __init__(self, typed):
        self.typed = typed

    def text(self):
        return self.typed


class Trimmed:
    """An example decorator: it removes the spaces at both ends."""

    def __init__(self, inner):
        self.inner = inner

    def text(self):
        return self.inner.text().strip()


def format_legacy(typed, censor=False, shout=False, sign=None):
    out = typed.strip()
    if censor:
        out = out.replace("stupid", "******")
    if shout:
        out = out.upper()
    if sign:
        out = out + " - " + sign
    return out


class Censored:
    """Every "stupid" becomes "******"."""

    def __init__(self, inner):
        self.inner = inner

    def text(self):
        # TODO 1
        return self.inner.text().replace("stupid", "******")


class Shouted:
    """All upper case."""

    def __init__(self, inner):
        self.inner = inner

    def text(self):
        # TODO 2
        return self.inner.text().upper()


class Signed:
    """Adds " - <name>" at the end."""

    def __init__(self, inner, name):
        self.inner = inner
        self.name = name

    def text(self):
        # TODO 3
        return self.inner.text() + " - " + self.name


class Limited:
    """STRETCH: at most `limit` characters. When it cuts, it adds "..." at the end."""

    def __init__(self, inner, limit):
        self.inner = inner
        self.limit = limit

    def text(self):
        # STRETCH
        text = self.inner.text()
        if len(text) > self.limit:
            return text[:self.limit] + "..."
        return text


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
        eq("you are ******, ****** bot", Censored(Plain("you are stupid, stupid bot")).text())
    check('1. Censored hides every "stupid"', False, t1)

    def t2():
        eq("HELLO", Shouted(Plain("hello")).text())
    check("2. Shouted makes it upper case", False, t2)

    def t3():
        eq("see you at 9 - Aziz", Signed(Plain("see you at 9"), "Aziz").text())
    check("3. Signed adds the name at the end", False, t3)

    def t4():
        m = Plain("hello")
        eq("HELLO - Aziz", Signed(Shouted(m), "Aziz").text())
        eq("HELLO - AZIZ", Shouted(Signed(m, "Aziz")).text())
    check("4. the order of the wrappers matters", False, t4)

    def t5():
        typed = "  stupid idea  "
        m = Signed(Shouted(Censored(Trimmed(Plain(typed)))), "Malika")
        eq("****** IDEA - Malika", m.text())
        eq(format_legacy(typed, censor=True, shout=True, sign="Malika"), m.text())
    check("5. the same result as today's code", False, t5)

    def t6():
        eq("hello...", Limited(Plain("hello world"), 5).text())
        eq("hi", Limited(Plain("hi"), 5).text())
    check("6. stretch: Limited", True, t6)
    summary()


if __name__ == "__main__":
    run()
