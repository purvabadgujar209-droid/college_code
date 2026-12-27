def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    while i<=j:
        while i<=high and arr[i]<pivot:
            i=i+1
        while j >low  and arr[j]>pivot:
            j=j-1
        if i <j:
            arr[i],arr[j]=arr[j],arr[i]
        arr[j],arr[low]=arr[low],arr[j]
        
        return j
def quick(arr,low,high):
    if low<high:
        p=partition (arr,low,high)
        quick(arr,p+1,high)
        quick(arr,low,p-1)
arr=[3,4,6,7,7,9,8,78]
quick(arr,0,len(arr)-1)
print("sorted",arr)

    
    