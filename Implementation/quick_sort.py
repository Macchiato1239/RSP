"""Contain implementation for quick sort"""
def partition(arr, start, end) -> int:
    """We modify directly to the original array"""
    pivot=arr[end]
    #Pick the last one in the given array as pivot
    #This is so that we dont have to manually skip process the pivot itself
    a=start
    # a is the index of the last valid value
    # If a value > pivot, a does not increase, therefore the next valid one will swap with them
    # Otherwise the valid will just swap with itself and doesnt change
    for i in range(start,end):
        if arr[i] < pivot:
            arr[i], arr[a] = arr[a], arr[i] #Swapping
            a+=1

    arr[end], arr[a] = arr[a], arr[end]
    # Swapping the pivot with the first invalid one
    return a

def quick_sort(arr, start, end):
    if start<end:
        a = partition(arr, start, end)
        quick_sort(arr, start, a-1)
        quick_sort(arr, a+1, end)
arr=[5,2,8,1,3,10]
quick_sort(arr, 0, len(arr)-1)
print(arr)