arr = [10, 20, 30, 40, 50]
key = 30

low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == key:
        print("Found at index:", mid)
        break
    elif key > arr[mid]:
        low = mid + 1
    else:
        high = mid - 1
