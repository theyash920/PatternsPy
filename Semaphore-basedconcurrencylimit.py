#All 100 tasks are created, but the semaphore lets only 10 run the request section at a time. The others wait at async with sem and enter as slots free up. This respects rate limits and avoids exhausting sockets.

import asyncio
import aiohttp

async def fetch(session, sem, url):
    async with sem:                       # at most N inside at once
        async with session.get(url) as resp:
            return await resp.text()

async def main():
    sem = asyncio.Semaphore(10)
    urls = [f"https://httpbin.org/get?i={i}" for i in range(100)]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch(session, sem, u) for u in urls),
                                       return_exceptions=True)
    print(len(results))

asyncio.run(main())