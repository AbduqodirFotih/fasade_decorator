# DC3 · Decorator · easy: notifications (Python)
# Run: python3 dc3_notify.py        (Python 3.8 or newer, nothing to install)

outbox = []  # everything that is "sent" lands here, so the checks can see it


class EmailNotifier:
    """Every notifier has send(message). Everybody gets an email."""

    def send(self, message):
        outbox.append(f"email: {message}")


class EmailAndSmsLegacy:
    def send(self, message):
        outbox.append(f"email: {message}")
        outbox.append(f"sms: {message}")


class SmsNotifier:
    """The inner notifier sends first, then add "sms: <message>"."""

    def __init__(self, inner):
        self.inner = inner

    def send(self, message):
        # TODO 1
        self.inner.send(message)
        outbox.append(f"sms: {message}")


class TelegramNotifier:
    """The inner notifier first, then "telegram: <message>"."""

    def __init__(self, inner):
        self.inner = inner

    def send(self, message):
        # TODO 2
        self.inner.send(message)
        outbox.append(f"telegram: {message}")


def notifier_for(channels):
    """The notifier for a user's settings: start with an EmailNotifier, then
    wrap it once for every channel in the list, in order: "sms" or "telegram"."""
    # TODO 3
    notifier = EmailNotifier()
    wrappers = {"sms": SmsNotifier, "telegram": TelegramNotifier}
    for channel in channels:
        notifier = wrappers[channel](notifier)
    return notifier


class Urgent:
    """STRETCH: puts "URGENT: " in front of the message, then passes it on."""

    def __init__(self, inner):
        self.inner = inner

    def send(self, message):
        # STRETCH
        self.inner.send("URGENT: " + message)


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
        outbox.clear()
        SmsNotifier(EmailNotifier()).send("hi")
        eq(["email: hi", "sms: hi"], outbox)
    check("1. SmsNotifier: email first, then sms", False, t1)

    def t2():
        outbox.clear()
        TelegramNotifier(EmailNotifier()).send("hi")
        eq(["email: hi", "telegram: hi"], outbox)
    check("2. TelegramNotifier: email first, then telegram", False, t2)

    def t3():
        outbox.clear()
        TelegramNotifier(SmsNotifier(EmailNotifier())).send("exam at 9")
        eq(["email: exam at 9", "sms: exam at 9", "telegram: exam at 9"], outbox)
    check("3. three channels from two small wrappers", False, t3)

    def t4():
        outbox.clear()
        notifier_for(["telegram"]).send("x")
        eq(["email: x", "telegram: x"], outbox)
        outbox.clear()
        notifier_for([]).send("x")
        eq(["email: x"], outbox)
        outbox.clear()
        notifier_for(["sms", "telegram"]).send("x")
        eq(["email: x", "sms: x", "telegram: x"], outbox)
    check("4. notifier_for builds the wrappers from the user's settings", False, t4)

    def t5():
        outbox.clear()
        EmailAndSmsLegacy().send("hi")
        today = list(outbox)
        outbox.clear()
        SmsNotifier(EmailNotifier()).send("hi")
        eq(today, outbox)
    check("5. the same as today's EmailAndSms class, with no new class", False, t5)

    def t6():
        outbox.clear()
        Urgent(SmsNotifier(EmailNotifier())).send("exam moved")
        eq(["email: URGENT: exam moved", "sms: URGENT: exam moved"], outbox)
    check("6. stretch: Urgent", True, t6)
    summary()


if __name__ == "__main__":
    run()
