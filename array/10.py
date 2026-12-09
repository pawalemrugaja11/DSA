arr = [10, 20, 10, 30, 20, 40]

new_arr = []

for i in arr:
    if i not in new_arr:
        new_arr.append(i)

print("Original Array:", arr)
print("After Removing Duplicates:", new_arr)
