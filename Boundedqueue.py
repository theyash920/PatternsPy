#Two conditions share one lock: not_full for producers and not_empty for consumers. A thread waits in a while loop, not an if, because it must re-check the condition after waking. After changing the queue, I notify the other side."

import threading
from collections import deque

class BoundedBlockingQueue(object):

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.q = deque()
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def enqueue(self, element: int) -> None:
        with self.not_full:
            while len(self.q) == self.capacity:
                self.not_full.wait()
            self.q.append(element)
            self.not_empty.notify()

    def dequeue(self) -> int:
        with self.not_empty:
            while len(self.q) == 0:
                self.not_empty.wait()
            item = self.q.popleft()
            self.not_full.notify()
            return item

    def size(self) -> int:
        with self.lock:
            return len(self.q)