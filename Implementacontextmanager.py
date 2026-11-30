from contextlib import contextmanager
from io import StringIO

@contextmanager
def text_buffer():
    buffer = StringIO()
    try:
        yield buffer
    finally:
        buffer.close()

with text_buffer() as buffer:
    buffer.write("ready")
    print(buffer.getvalue())
print(buffer.closed)
