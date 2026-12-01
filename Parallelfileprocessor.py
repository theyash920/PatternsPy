#Each file is independent, so I map the work across a process pool. I use processes, not threads, when the per-file work is CPU-heavy, because separate processes bypass the GIL. If it is mostly disk or network I/O, a ThreadPoolExecutor is enough.

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

def process_file(path):
    count = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            count += len(line.split())
    return path, count

if __name__ == "__main__":
    files = list(Path("data").glob("*.txt"))
    with ProcessPoolExecutor() as ex:
        for path, words in ex.map(process_file, files):
            print(path, words)