arr = [4, 2, 2, 8, 3, 3, 1]

count = [0] * (max(arr)+1)

for num in arr:
    count[num] += 1

result = []

for i in range(len(count)):
    result.extend([i] * count[i])

print(result)
