def binary(arr,key):
    low=0
    high=len(arr)-1
    # key=int(input("enter"))
    while low<=high:
        mid=(low+high)//2
        
        if key==arr[mid]:
            print("found")
            break

        elif key>arr[mid]:
            low=mid+1
        else:
            high=mid-1
    else:
        print("not found")
arr=list(map(int,input("element").split()))
arr.sort()
print("sorted",arr)