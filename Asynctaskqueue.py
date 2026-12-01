#It is producer-consumer with asyncio.Queue. Workers loop forever on await q.get(). Each calls task_done() when finished, so q.join() returns once every item is processed. Then I cancel the idle workers and await them to clean up

import asyncio

async def worker(name, q):
    while True:
        item = await q.get()
        try:
            await asyncio.sleep(0.1)               # simulate work
            print(f"{name} processed {item}")
        finally:
            q.task_done()

async def main():
    q = asyncio.Queue(maxsize=20)
    workers = [asyncio.create_task(worker(f"w{i}", q)) for i in range(3)]

    for i in range(10):
        await q.put(i)                             # blocks if queue is full

    await q.join()                                 # wait until all items processed
    for w in workers:
        w.cancel()
    await asyncio.gather(*workers, return_exceptions=True)

asyncio.run(main())