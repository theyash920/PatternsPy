#Write a @retry(times=3) decorator factory that re-runs the decorated function up to times attempts if it raises an exception. If all attempts fail, re-raise the last exception. Demonstrate it on a function that fails twice and succeeds on the third call.
import functools
def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, times + 1):
                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception as e:
                    last_exception = e
                    print(f"Attempt {attempt} failed: {e}")
            raise last_exception
        return wrapper
    return decorator




# Simulated flaky function
call_count = 0
@retry(times=3)
def flaky_call():
    global call_count
    call_count += 1
    if call_count < 3:
        raise RuntimeError("temporary failure")
    print(f"Attempt {call_count} succeeded.")
    return "success"
print("Result:", flaky_call())