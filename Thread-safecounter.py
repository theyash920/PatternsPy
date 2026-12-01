# += is not atomic. It is a read, an add and a write, so two threads can read the same value and one update is lost (a race condition). A Lock makes the whole sequence a critical section.

import threading

class Counter:
    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()

    def increment(self, n=1):
        with self._lock:
            self._value += n

    @property
    def value(self):
        with self._lock:
            return self._value

c = Counter()
threads = [threading.Thread(target=lambda: [c.increment() for _ in range(100_000)]) for _ in range(10)]
for t in threads: t.start()
for t in threads: t.join()
print(c.value)   # 1000000