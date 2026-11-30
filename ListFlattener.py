#Use yield from to create a recursive generator that flattens a nested list
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item



            

nested = [1, [2, [3, 4], 5], [6, 7], 8]

for value in flatten(nested):
    print(value, end=" ")