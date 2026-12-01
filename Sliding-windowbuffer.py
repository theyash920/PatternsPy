#I keep a deque of the last size values and a running sum. A new value is appended, and when the window is too big the oldest is popped from the left and subtracted. Each call is O(1) instead of re-summing the window.

from collections import deque

class MovingAverage:

    def __init__(self, size: int):
        self.size = size
        self.window = deque()
        self.total = 0

    def next(self, val: int) -> float:
        self.window.append(val)
        self.total += val
        if len(self.window) > self.size:
            self.total -= self.window.popleft()
        return self.total / len(self.window)