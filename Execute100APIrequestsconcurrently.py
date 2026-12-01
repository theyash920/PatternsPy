#Each request spends most of its time waiting on the network. With asyncio, one thread runs all 100 coroutines, and while one waits, the event loop runs another. gather schedules them all and returns results in input order. I share one ClientSession for connection pooling.


import asyncio
import aiohttp

async def fetch(session, url):
    async with session.get(url) as resp:
        return await resp.text()

async def main():
    urls = [f"https://httpbin.org/get?i={i}" for i in range(100)]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch(session, u) for u in urls),
                                       return_exceptions=True)
    ok = [r for r in results if not isinstance(r, Exception)]
    print(len(ok), "succeeded")

asyncio.run(main())