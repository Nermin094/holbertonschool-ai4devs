# Intended: return last n items

def last_items(items, n):
    return items[-n-1:]

numbers = [1, 2, 3, 4, 5]
print(last_items(numbers, 2))