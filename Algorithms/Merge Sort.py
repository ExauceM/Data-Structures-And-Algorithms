"""
Merge sort

Divide and conquer: split the array in half, sort each half recursively, then merge
the two sorted halves into one sorted array.

Time:  O(n log n)  log n levels of splitting, O(n) merging work per level
Space: O(n)        the merged arrays are new lists
"""

def merge_sort(array):

    if len(array) <= 1:
        return array

    else:
        mid = len(array) // 2
        left_arr = merge_sort(array[:mid])
        right_arr = merge_sort(array[mid:])

    return merge(left_arr, right_arr)

def merge(array1, array2):

    sorted_array = []
    j = 0
    i = 0

    while i < len(array1) and j < len(array2):
        if array1[i] < array2[j]:
            sorted_array.append(array1[i])
            i += 1

        else:
            sorted_array.append(array2[j])
            j += 1
    sorted_array.extend(array1[i:])
    sorted_array.extend(array2[j:])

    return sorted_array

int_array = [100, 3, 12, 43, 55, 132, 43, 2, 1, 44, 23, 87, 65]

print(merge_sort(int_array))
