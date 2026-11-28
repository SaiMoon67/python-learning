nums = [3, 1, 3, 2, 5, 1, 4]
def unique_sorted(items):
    items = set(items)
    items = sorted(items, reverse = True)
    return items

print(f"{unique_sorted(nums)}")
print(f"{nums}")

