#I stream line by line and process in fixed-size batches, so memory is O(batch_size) regardless of file size. Batching suits DB inserts or API calls, because per-record calls are slow. I flush the final partial batch after the loop

import json

def process_jsonl(path, handler, batch_size=1000):
    batch = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                batch.append(json.loads(line))
            except json.JSONDecodeError:
                continue
            if len(batch) >= batch_size:
                handler(batch)
                batch.clear()
        if batch:                             # flush the remainder
            handler(batch)