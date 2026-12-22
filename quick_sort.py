def parition(arr,low,high):
    pivot=arr[low]
    i=low
    j=high
    while i<=j:
        while i <=high and arr[i]<=pivot:
            i=i+1
        while j >low and arr[j]>=pivot:
            j=j-1
            if 