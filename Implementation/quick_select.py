from quick_sort import partition
def quick_select(arr, low, high, k):
    """Finding the kth smallest number"""
    if low == high:
        return arr[low]
    pivot_index = partition(arr, low, high)
    rank = pivot_index - low + 1
    #rank of the current pivot, the pivot itself will be the answer
    if rank > k:
        return quick_select(arr, low, pivot_index-1, k)
    elif rank < k:
        return quick_select(arr, pivot_index+1, high, k-rank)
    else:
        return arr[pivot_index]
    #
arr = [7, 2, 1, 6, 8, 5, 3, 4]
print(quick_select(arr, 0, len(arr)-1, 1))
