#Each stage is an async generator that pulls from the previous one with async for and yields to the next. Data flows one item at a time, so memory stays flat even for huge streams, and each stage can await I/O. It is the async version of your read_jsonl generator."

import asyncio

async def produce(n):                      # async generator: source
    for i in range(n):
        await asyncio.sleep(0.05)
        yield i

async def transform(source):               # stage 2
    async for x in source:
        yield x * x

async def filter_even(source):             # stage 3
    async for x in source:
        if x % 2 == 0:
            yield x

async def main():
    pipeline = filter_even(transform(produce(10)))
    async for result in pipeline:
        print(result)                      # 0 4 16 36 64

asyncio.run(main())