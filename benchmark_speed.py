
import time
import statistics

from query_normalizer_before import normalize_query as before
from query_normalizer import normalize_query as after

sample = "  Roza   kya HAI???  "
iterations = 300000
repeats = 9

# Warm up both functions
for _ in range(10000):
    before(sample)
    after(sample)

before_times = []
after_times = []

# Alternate the order to reduce timing bias
for i in range(repeats):
    functions = [before, after] if i % 2 == 0 else [after, before]
    results = {}

    for function in functions:
        start = time.perf_counter()

        for _ in range(iterations):
            function(sample)

        elapsed = time.perf_counter() - start
        results[function] = elapsed / iterations * 1_000_000

    before_times.append(results[before])
    after_times.append(results[after])

old_speed = statistics.median(before_times)
new_speed = statistics.median(after_times)

print("REPEATED SPEED BENCHMARK")
print(f"Iterations per repetition: {iterations}")
print(f"Repetitions: {repeats}")
print(f"Original median: {old_speed:.3f} microseconds")
print(f"Updated median:  {new_speed:.3f} microseconds")

change = ((new_speed - old_speed) / old_speed) * 100
print(f"Time overhead: {change:.2f}%")


