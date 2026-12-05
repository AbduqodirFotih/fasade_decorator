# FC3 · Facade · easy: an online judge (Python)
# Run: python3 fc3_judge.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.

# ======================= GIVEN: do NOT edit =============================
# The three parts of an online judge, like the one LeetCode runs.
# The compiler is fake: it knows three tiny programs by name.
PROGRAMS = {"double": lambda x: x * 2, "square": lambda x: x * x, "add1": lambda x: x + 1}


class Compiler:
    def __init__(self):
        self.calls = 0

    def compile(self, source):
        """A program, or None on a compilation error."""
        self.calls += 1
        return PROGRAMS.get(source)


class Sandbox:
    def run(self, program, value):
        return program(value)


class Checker:
    def same(self, output, expected):
        return output == expected


# ======================= TODAY'S CODE (works, but look at it) ===========
# The website, the Telegram bot and the teacher's script each repeat these
# steps. This copy compiles again for EVERY test: 50 tests, 50 compilations.
def submit_legacy(compiler, sandbox, checker, source, tests):
    for i, (value, expected) in enumerate(tests):
        program = compiler.compile(source)
        if program is None:
            return "compilation error"
        if not checker.same(sandbox.run(program, value), expected):
            return f"wrong answer on test {i + 1}"
    return "accepted"


# ======================= YOUR CODE ======================================
class Judge:
    """A test is (input, expected), for example (3, 9)."""

    def __init__(self):
        self.compiler = Compiler()
        self.sandbox = Sandbox()
        self.checker = Checker()

    def run(self, source, value):
        """Run the source on one input: the output, or None on a compilation error."""
        # TODO 1: program = self.compiler.compile(source). None? return None.
        # Otherwise return self.sandbox.run(program, value).
        program = self.compiler.compile(source)
        if program is None:
            return None
        return self.sandbox.run(program, value)

    def submit(self, source, tests):
        """Compile ONCE, then check the tests in order. Returns "accepted",
        "wrong answer on test 2" (counting from 1) or "compilation error"."""
        # TODO 2: compile ONCE (None? "compilation error"). Then for each test
        # (value, expected): checker.same(...) False? f"wrong answer on test {i + 1}".
        # All passed? "accepted".
        program = self.compiler.compile(source)
        if program is None:
            return "compilation error"
        for number, (value, expected) in enumerate(tests, start=1):
            output = self.sandbox.run(program, value)
            if not self.checker.same(output, expected):
                return f"wrong answer on test {number}"
        return "accepted"

    def score(self, source, tests):
        """How many tests pass. 0 on a compilation error."""
        # TODO 3: compile once (None? 0), then count the tests that pass.
        program = self.compiler.compile(source)
        if program is None:
            return 0
        passed = 0
        for value, expected in tests:
            output = self.sandbox.run(program, value)
            if self.checker.same(output, expected):
                passed += 1
        return passed

    def best(self, sources, tests):
        """STRETCH: the source with the best score (the first one on a tie)."""
        # STRETCH: self.score(...) for every source; keep the first one with the top score.
        tests = tuple(tests)
        return max(sources, key=lambda source: self.score(source, tests), default=None)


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


SQUARES = [(2, 4), (3, 9), (5, 25)]


def run():
    def t1():
        j = Judge()
        eq(8, j.run("double", 4))
        eq(None, j.run("oops", 4))
    check("1. run: one input, or None on a compilation error", False, t1)

    def t2():
        eq("accepted", Judge().submit("square", SQUARES))
    check("2. submit: accepted", False, t2)

    def t3():
        j = Judge()
        eq("wrong answer on test 2", j.submit("double", SQUARES))
        eq("compilation error", j.submit("oops", SQUARES))
    check("3. submit: wrong answer, compilation error", False, t3)

    def t4():
        fifty = [(i, i + 1) for i in range(50)]
        c = Compiler()
        submit_legacy(c, Sandbox(), Checker(), "add1", fifty)
        eq(50, c.calls)
        j = Judge()
        eq("accepted", j.submit("add1", fifty))
        eq(1, j.compiler.calls)
    check("4. 50 tests, ONE compilation (today's code: 50)", False, t4)

    def t5():
        j = Judge()
        eq(2, j.score("double", [(2, 4), (3, 9), (0, 0)]))
        eq(0, j.score("oops", SQUARES))
    check("5. score: how many tests pass", False, t5)

    def t6():
        j = Judge()
        eq("square", j.best(["add1", "double", "square"], SQUARES))
        eq("double", j.best(["double", "add1"], [(1, 2)]))
    check("6. stretch: best", True, t6)
    summary()


if __name__ == "__main__":
    run()
