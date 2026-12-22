def bubble_sort(arr):
    for  i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[67,34,56,34,56,78,23]
print("sorted",bubble_sort(arr))
            