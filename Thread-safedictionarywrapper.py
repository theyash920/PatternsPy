#I wrap a normal dict and guard every operation with a lock using with. The important point is that individual operations being safe is not enough. d[k] += 1 is a read, then a write, so another thread can slip in between. That is why I provide an atomic update_atomic method that holds the lock for the whole read-modify-write


import threading

class ThreadSafeDict:
    def __init__(self):
        self._data = {}
        self._lock = threading.RLock()

    def __getitem__(self, key):
        with self._lock:
            return self._data[key]

    def __setitem__(self, key, value):
        with self._lock:
            self._data[key] = value

    def __delitem__(self, key):
        with self._lock:
            del self._data[key]

    def __len__(self):
        with self._lock:
            return len(self._data)

    def get(self, key, default=None):
        with self._lock:
            return self._data.get(key, default)

    def setdefault(self, key, default=None):
        with self._lock:
            return self._data.setdefault(key, default)

    def update_atomic(self, key, func, default=0):
        """Atomic read-modify-write, e.g. counters."""
        with self._lock:
            self._data[key] = func(self._data.get(key, default))
            return self._data[key]