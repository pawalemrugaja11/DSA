arr = [10, 20, 30, 20, 40, 10]

new_arr = []

for x in arr:
    if x not in new_arr:
        new_arr.append(x)

print("Without Duplicate:", new_arr)
