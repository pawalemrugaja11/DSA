import heapq

arr = [5, 2, 8, 1, 3]

heapq.heapify(arr)

result = []

while arr:
    result.append(heapq.heappop(arr))

print(result)
