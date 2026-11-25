#Re-implement a simplified version of the range() function using a generator.
def custom_range(start, stop, step=1):
    current = start
    while current < stop:
        yield current
        current += step
for num in custom_range(2, 10, 2):
    print(num, end=" ")