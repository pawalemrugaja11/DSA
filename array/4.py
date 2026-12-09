arr = [10, 45, 20, 80, 30]

smallest = arr[0]

for i in arr:
    if i < smallest:
        smallest = i

print("Smallest Element:", smallest)
