"""
Selection sort

Builds the sorted array from the left. On each pass it finds the smallest remaining
element and swaps it into the next position.

Time:  O(n^2)  n passes, each scanning the unsorted part
Space: O(1)    sorts in place
"""

def SelectionSortAlgo(array):

    for i in range(len(array) - 1):
        min = i
        for j in range(i + 1, len(array)):
            if array[min] > array[j]:
                min = j
                j += 1
        temp = array[i]
        array[i] = array[min]
        array[min] = temp
        i += 1

    return array

int_array = [9, 7, 2, 6, 4, 8, 5, 3, 1]

sortedArray = SelectionSortAlgo(int_array)
print(sortedArray)
