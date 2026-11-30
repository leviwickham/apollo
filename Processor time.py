#processor time
import time
start = time.perf_counter()
for n in range(1_000_000_000):
    continue
endit = time.perf_counter()
diff = endit - start
print("processor time ", diff, "seconds")