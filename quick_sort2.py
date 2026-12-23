def partition(arr,low,high):
    pivot=arr[low]
    i=low
    j=high
    
    while i <=j:
        while i<=high and arr[i]<=pivot:
            i=i+1
        while j >low and arr[j]>pivot:
            j=j-1
            
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
        
    arr[j], arr[low] = arr[low], arr[j]
    return j
def quick_sort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)
        
        quick_sort(arr,p+1,high)
        quick_sort(arr,low,p-1)
        
        
arr=[12,34,56,7,82,32,9]

quick_sort(arr,0,len(arr)-1)
print("sorted",arr)       