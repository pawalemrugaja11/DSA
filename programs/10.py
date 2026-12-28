def q_sort(arr):
    if len(arr)<=1:
        return arr

    pivot=arr[0]
    left=[x for x in arr[1:]if x<pivot]
    right=[x for x in arr[1:]if x>=pivot]
    return q_sort(left)+[pivot]+q_sort(right)

arr=[56,45,67,89,34,54,32,1]
print(arr)
arr=q_sort(arr)
print(arr)
