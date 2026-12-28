def b_search(arr,key):
    low=0
    high=len(arr)-1

    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=high-1

    return -1

arr=[10,20,30,40,50]
print(arr)

key=int(input("enter key : "))
result=b_search(arr,key)

if result != -1:
    print("key found at pos : ",result+1)
else:
    print("element not found")    
