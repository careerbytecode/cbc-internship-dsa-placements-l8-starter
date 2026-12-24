"""The core of the time limit checker: how many steps each approach takes for n items and how many steps the judge of
your practice drive runs in a second. No web code here."""
import math
import random

import dsa2_data as DD

from app.my_set import SET   # Day 1 writes app/my_set.py with your set number;      # your set number: the practice drive
TITLE = "Will it pass?"
STEPS = {"brute force pairs O(n^2)": lambda n: n * n, "three loops O(n^3)": lambda n: n ** 3,
         "sorting O(n log n)": lambda n: n * max(1, math.log2(n)), "two pointers O(n)": lambda n: n,
         "hash map O(n)": lambda n: 2 * n, "binary search O(log n)": lambda n: max(1, math.log2(n)),
         "all subsets O(2^n)": lambda n: 2 ** min(n, 200), "prefix sums + queries O(n)": lambda n: 3 * n}
FIELDS = {"approach": {"type": "choice", "choices": list(STEPS)}, "n": {"type": "int", "min": 1, "max": 10000000},
          "time_limit_s": {"type": "int", "min": 1, "max": 10}}
PER_SECOND = 100_000_000 - 2_000_000 * (SET % 5)    # judges differ a little: this drive's judge, steps per second


def predict(x):
    """x = approach, n and time_limit_s. Returns label, score (percent of the time used, max 100) and the why."""
    steps = STEPS[x["approach"]](x["n"]); budget = PER_SECOND * x["time_limit_s"]
    used = steps / budget
    label = "passes" if used <= 0.5 else "tight" if used <= 1 else "too slow"
    why = [f"about {steps:,.0f} steps for n = {x['n']:,}", f"the judge runs about {budget:,} steps in {x['time_limit_s']} s"]
    if label == "too slow":
        why.append("try a pattern with a smaller step count (sorting, two pointers, a hash map)")
    return {"label": label, "score": int(min(100, 100 * used)), "why": why}


def sample(s, k):
    """A real-looking question for set s: an approach and the input size of a round."""
    r = random.Random(5200 + 31 * s + k)
    return {"approach": r.choice(list(STEPS)), "n": r.choice([10, 20, 1000, 5000, 100000, 200000, 1000000]), "time_limit_s": r.choice([1, 1, 2])}


CASES = [   # 8 cases a placement trainer checked
    ({"approach": "two pointers O(n)", "n": 100000, "time_limit_s": 1}, "passes"),
    ({"approach": "sorting O(n log n)", "n": 200000, "time_limit_s": 1}, "passes"),
    ({"approach": "binary search O(log n)", "n": 10000000, "time_limit_s": 1}, "passes"),
    ({"approach": "brute force pairs O(n^2)", "n": 1000, "time_limit_s": 1}, "passes"),
    ({"approach": "brute force pairs O(n^2)", "n": 1000000, "time_limit_s": 2}, "too slow"),
    ({"approach": "three loops O(n^3)", "n": 5000, "time_limit_s": 2}, "too slow"),
    ({"approach": "all subsets O(2^n)", "n": 60, "time_limit_s": 10}, "too slow"),
    ({"approach": "all subsets O(2^n)", "n": 20, "time_limit_s": 1}, "passes"),
]
