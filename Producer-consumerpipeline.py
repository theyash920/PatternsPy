#queue.Queue is already thread-safe and blocks on full or empty, so the producer and consumer don't need extra locks. A sentinel value tells the consumer to stop.

import threading, queue

q = queue.Queue(maxsize=5)
SENTINEL = None

def producer(n):
    for i in range(n):
        q.put(i)                 # blocks if queue is full
    q.put(SENTINEL)

def consumer():
    while True:
        item = q.get()           # blocks if queue is empty
        if item is SENTINEL:
            break
        print("consumed", item)

p = threading.Thread(target=producer, args=(10,))
c = threading.Thread(target=consumer)
p.start(); c.start()
p.join(); c.join()