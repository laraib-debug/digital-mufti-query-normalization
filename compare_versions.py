
import time
import statistics

from query_normalizer_before import normalize_query as before
from query_normalizer import normalize_query as after

test_cases = [
    ("Extra spaces", "  Hello   World  ", "hello world"),
    ("Uppercase English", "WHAT IS FASTING?", "what is fasting?"),
    ("Urdu text", "روزہ کیا ہے؟", "روزہ کیا ہے؟"),
    ("Roman Urdu", "Roza   kya hai", "roza kya hai"),
    ("Empty input", "", ""),
    ("Spaces only", "    ", ""),
    ("Repeated punctuation", "Hello!!!", "hello!"),
    ("Urdu repeated punctuation", "روزہ کیا ہے؟؟؟", "روزہ کیا ہے؟"),
    ("Zero-width Roman Urdu", "Roza\u200bkya hai", "roza kya hai"),
    ("Zero-width Urdu", "روزہ\u200bکیا ہے؟", "روزہ کیا ہے؟"),
    ("Invalid input", 123, TypeError),
]

def check(function, query, expected):
    try:
        result = function(query)
        if expected is TypeError:
            return False, repr(result)
        return result == expected, repr(result)
    except Exception as error:
        return isinstance(error, expected), type(error).__name__

print("BEFORE AND AFTER COMPARISON")
print("-" * 60)

before_pass = 0
after_pass = 0

for name, query, expected in test_cases:
    old_ok, old_result = check(before, query, expected)
    new_ok, new_result = check(after, query, expected)

    before_pass += old_ok
    after_pass += new_ok

    print(f"\n{name}")
    print(f"Before: {old_result} [{'PASS' if old_ok else 'FAIL'}]")
    print(f"After:  {new_result} [{'PASS' if new_ok else 'FAIL'}]")

total = len(test_cases)

print("\n" + "-" * 60)
print("TEST SUMMARY")
print(f"Total tests: {total}")
print(f"Before: {before_pass}/{total} ({before_pass / total * 100:.2f}%)")
print(f"After:  {after_pass}/{total} ({after_pass / total * 100:.2f}%)")

print("\nSPEED TEST (100,000 calls, 5 repetitions)")

sample = "  Roza   kya HAI???  "
iterations = 100000
repeats = 5

def measure(function):
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        for _ in range(iterations):
            function(sample)
        times.append(time.perf_counter() - start)
    return statistics.median(times) / iterations * 1_000_000

old_speed = measure(before)
new_speed = measure(after)

print(f"Before: {old_speed:.3f} microseconds per call")
print(f"After:  {new_speed:.3f} microseconds per call")

change = ((new_speed - old_speed) / old_speed) * 100
print(f"Time overhead: {change:.2f}%")
