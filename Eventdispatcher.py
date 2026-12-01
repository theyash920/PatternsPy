#It's the observer pattern. A dict maps event names to lists of callbacks. emit calls every subscriber with the event's arguments.

from collections import defaultdict

class EventDispatcher:
    def __init__(self):
        self._handlers = defaultdict(list)    # event name -> list of callbacks

    def subscribe(self, event, handler):
        self._handlers[event].append(handler)

    def unsubscribe(self, event, handler):
        if handler in self._handlers[event]:
            self._handlers[event].remove(handler)

    def emit(self, event, *args, **kwargs):
        for handler in list(self._handlers[event]):   # copy: safe if a handler unsubscribes
            handler(*args, **kwargs)

d = EventDispatcher()
d.subscribe("greet", lambda name: print(f"Hello {name}"))
d.emit("greet", "Yash")