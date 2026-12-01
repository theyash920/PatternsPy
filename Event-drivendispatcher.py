#Handlers are stored per event, sorted by priority. emit iterates over a copy so handlers can unsubscribe safely, removes once handlers before calling them, and wraps each call in try/except so one failing handler doesn't block the others


import logging
from collections import defaultdict

class EventBus:
    def __init__(self):
        self._handlers = defaultdict(list)    # event -> [(priority, handler, once)]

    def on(self, event, handler, priority=0, once=False):
        self._handlers[event].append((priority, handler, once))
        self._handlers[event].sort(key=lambda h: -h[0])   # high priority first
        return lambda: self.off(event, handler)           # unsubscribe function

    def once(self, event, handler, priority=0):
        return self.on(event, handler, priority, once=True)

    def off(self, event, handler):
        self._handlers[event] = [h for h in self._handlers[event] if h[1] != handler]

    def emit(self, event, *args, **kwargs):
        for priority, handler, once in list(self._handlers[event]):
            if once:
                self.off(event, handler)
            try:
                handler(*args, **kwargs)
            except Exception:
                logging.exception("handler failed for %s", event)

bus = EventBus()
bus.on("order", lambda o: print("email", o))
bus.once("order", lambda o: print("first order bonus", o), priority=5)
bus.emit("order", 101)
bus.emit("order", 102)