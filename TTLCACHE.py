import time
class TTLCache:
    def __init__(self):
        self.store = {}  # key -> (value, expiry_time)

    def set(self, key, value, ttl):
        # ttl is in seconds; expiry is an absolute timestamp
        self.store[key] = (value, time.time() + ttl)

    def get(self, key):
        if key not in self.store:
            return None
        value, expiry = self.store[key]
        if time.time() >= expiry:
            del self.store[key]   # lazy cleanup
            return None
        return value

    def delete(self, key):
        if key in self.store:
            del self.store[key]
            return True
        return False