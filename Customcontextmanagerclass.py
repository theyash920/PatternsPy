#with calls __enter__ on entry and __exit__ on exit, even if an exception occurs. __exit__ receives the exception details, and returning True suppresses the exception, while False lets it propagate


class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self                      # bound to the "as" variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.elapsed = time.time() - self.start
        print(f"Elapsed: {self.elapsed:.3f}s")
        return False                     # False = don't swallow exceptions

with Timer() as t:
    sum(range(10**6))