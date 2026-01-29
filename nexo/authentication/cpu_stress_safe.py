import multiprocessing
import time
import math

DURATION = 20

def burn():
    end = time.time() + DURATION
    x = 0.0001
    while time.time() < end:
        x = math.sqrt(x * x + 1.234567)

if __name__ == "__main__":
    print("Starting multi-core CPU hike...")
    procs = []
    for _ in range(multiprocessing.cpu_count()):
        p = multiprocessing.Process(target=burn)
        p.start()
        procs.append(p)

    for p in procs:
        p.join()

    print("CPU hike finished")
