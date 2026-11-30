#Write a generator that takes an iterable and yields chunks of a specific size (e.g., process a list of 100 items in batches of 10).

def batch(iterable, batch_size):
    items = list(iterable)
    for i in range(0, len(items), batch_size):
        yield items[i : i + batch_size]

for chunk in batch(range(1, 11), 3):
    print(chunk)
 