def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

def find_largest(arr):
    largest = arr[0]
    for x in arr[1:]:
        if x > largest:
            largest = x
    return largest

def find_sum(arr):
    total = 0
    for x in arr:
        total += x
    return total

data = [41, 18, 56, 9, 73, 27, 35, 12]
print("List:", data)
for key in [56, 40]:
    pos = linear_search(data, key)
    print(f"Element {key} found at index {pos}" if pos != -1 else f"Element {key} not found")
print("Largest element:", find_largest(data))
print("Sum of elements:", find_sum(data))
