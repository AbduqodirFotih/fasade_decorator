# FC1 · Facade · easy: a smart home (Python)
# Run: python3 fc1_home.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.

# ======================= GIVEN: do NOT edit =============================
# The parts of a smart home. Each one writes what it did to the log.
log = []


class Lights:
    def on(self):
        log.append("lights on")

    def off(self):
        log.append("lights off")


class Heating:
    def set(self, degrees):
        log.append(f"heating {degrees}")


class Door:
    def lock(self):
        log.append("door locked")

    def unlock(self):
        log.append("door unlocked")


class Alarm:
    def arm(self):
        log.append("alarm on")

    def disarm(self):
        log.append("alarm off")


# ======================= TODAY'S CODE (works, but look at it) ===========
# The phone app and the voice assistant each repeat the steps for leaving
# home. The voice assistant's copy forgot the alarm.
def phone_leave_legacy(lights, heating, door, alarm):
    lights.off()
    heating.set(16)
    door.lock()
    alarm.arm()


def voice_leave_legacy(lights, heating, door, alarm):
    lights.off()
    heating.set(16)
    door.lock()


# ======================= YOUR CODE ======================================
class SmartHome:
    """The facade: one simple method for each everyday task. It owns the parts
    and knows the right order. The parts stay public: you can still use them."""

    def __init__(self):
        self.lights = Lights()
        self.heating = Heating()
        self.door = Door()
        self.alarm = Alarm()

    def leave(self):
        """lights off, heating 16, door locked, alarm on"""
        # TODO 1: call the parts in this order: self.lights.off(),
        # self.heating.set(16), self.door.lock(), self.alarm.arm().
        self.lights.off()
        self.heating.set(16)
        self.door.lock()
        self.alarm.arm()

    def arrive(self):
        """alarm off FIRST (or it rings when the door opens), then door
        unlocked, lights on, heating 22"""
        # TODO 2: alarm.disarm() first, then door.unlock(), lights.on(), heating.set(22).
        self.alarm.disarm()
        self.door.unlock()
        self.lights.on()
        self.heating.set(22)

    def good_night(self):
        """door locked, lights off, heating 19. The alarm stays off: people are inside."""
        # TODO 3: door.lock(), lights.off(), heating.set(19). Don't touch the alarm.
        self.door.lock()
        self.lights.off()
        self.heating.set(19)

    def vacation(self):
        """STRETCH: like leave(), but heating 10"""
        # STRETCH: the same steps as leave(), with heating 10.
        self.lights.off()
        self.heating.set(10)
        self.door.lock()
        self.alarm.arm()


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
        log.clear()
        SmartHome().leave()
        eq(["lights off", "heating 16", "door locked", "alarm on"], log)
    check("1. leave(): four steps, in order", False, t1)

    def t2():
        log.clear()
        SmartHome().arrive()
        eq(["alarm off", "door unlocked", "lights on", "heating 22"], log)
    check("2. arrive(): the alarm goes off FIRST", False, t2)

    def t3():
        log.clear()
        SmartHome().good_night()
        eq(["door locked", "lights off", "heating 19"], log)
    check("3. good_night(): the alarm stays off", False, t3)

    def t4():
        log.clear()
        phone_leave_legacy(Lights(), Heating(), Door(), Alarm())
        phone = list(log)
        log.clear()
        voice_leave_legacy(Lights(), Heating(), Door(), Alarm())
        if log == phone:
            raise AssertionError("today: the voice assistant should differ")
        log.clear()
        SmartHome().leave()
        eq(phone, log)
    check("4. every caller now gets the same steps", False, t4)

    def t5():
        log.clear()
        home = SmartHome()
        home.arrive()
        home.heating.set(25)
        eq(5, len(log))
        eq("heating 25", log[4])
    check("5. the parts are still there to use directly", False, t5)

    def t6():
        log.clear()
        SmartHome().vacation()
        eq(["lights off", "heating 10", "door locked", "alarm on"], log)
    check("6. stretch: vacation()", True, t6)
    summary()


if __name__ == "__main__":
    run()
