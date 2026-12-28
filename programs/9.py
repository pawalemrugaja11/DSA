def m_sort(arr):
    if len(arr)>1:
        mid=len(arr)//2

        left=arr[:mid]
        right=arr[mid:]

        m_sort(left)
        m_sort(right)

        i=j=k=0

        while i< len(left) and j<len(right):
            if left[i]<right[j]:
                arr[k]=left[i]
                i+=1
            else:
                arr[k]=right[j]
                j+=1
            k+=1

        while i<len(left):
            arr[k]=left[i]
            i+=1
            k+=1

        while j<len(right):
            arr[k]=right[j]
            j+=1
            k+=1

arr=[29,21,67,34,23,78,90,54,67,78]

print("before sorting : ",arr)

m_sort(arr)

print("after sorting : ",arr)
