#I use a thread pool for I/O-bound work, because threads release the GIL while waiting. submit returns a future, as_completed yields results as they finish, and f.result() re-raises any exception from the worker.

from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def task(n):
    time.sleep(1)                # simulates I/O
    return n * n

with ThreadPoolExecutor(max_workers=5) as ex:
    futures = {ex.submit(task, i): i for i in range(10)}
    for f in as_completed(futures):
        try:
            print(futures[f], "->", f.result())
        except Exception as e:
            print(futures[f], "failed:", e)