def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    
    while i <=j:
        while i < j and arr(i)<pivot:
            i=i+1
        while 