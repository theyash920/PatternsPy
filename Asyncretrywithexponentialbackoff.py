#On failure I wait base * 2^attempt seconds, so 0.5, 1, 2, 4. I cap the delay and add random jitter so many clients don't retry in lockstep. I use await asyncio.sleep, not time.sleep, so the event loop stays free. After the last attempt I re-raise


import asyncio
import random

async def retry(func, *args, retries=5, base=0.5, cap=10.0, **kwargs):
    for attempt in range(retries):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            if attempt == retries - 1:
                raise                              # out of attempts
            delay = min(cap, base * 2 ** attempt)
            delay *= random.uniform(0.5, 1.5)      # jitter
            print(f"attempt {attempt+1} failed ({e}); retrying in {delay:.2f}s")
            await asyncio.sleep(delay)

# demo
calls = 0
async def flaky():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("boom")
    return "ok"

print(asyncio.run(retry(flaky)))