"""
Binary search

Finds the position of a target value in a sorted array. Each step compares the target
with the middle element and discards the half that cannot contain it.

Time:  O(log n)  the search range halves on every step
Space: O(1)      only a few index variables
"""

def BinarySearch(array, num):

    i = 0
    n = len(array)
    low = 0
    high = n - 1

    while low <= high:

        mid_ind = low + (high - low) // 2

        if array[mid_ind] < num:
            low = mid_ind + 1

        elif array[mid_ind] > num:
            high = mid_ind - 1

        else:
            return mid_ind

        i += 1
        print(f"Number of iterations: {i}")

    return -1

int_array = []
for i in range(10000000):
    int_array.insert(i, i)
#print(int_array)
int_search = BinarySearch(int_array, -6)
print(f"The element was found in position {int_search}")
