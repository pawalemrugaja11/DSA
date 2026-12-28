def b_sort(arr):
    n=len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    return arr

arr=[10,56,23,45,65,45]
print(arr)

arr=b_sort(arr)
print(arr)
