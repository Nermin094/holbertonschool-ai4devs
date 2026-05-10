# Intended: check if a number exists in a list

def contains(items, target):
    for i in range(len(items)):
        if items[i] = target:
            return True
    return False

print(contains([1, 2, 3], 2))