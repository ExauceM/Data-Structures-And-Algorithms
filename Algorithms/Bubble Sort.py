"""
Bubble sort

Repeatedly steps through the array, swapping neighbouring elements that are in the
wrong order. After pass i, the i largest elements are in their final places.

Time:  O(n^2)  up to n passes, each comparing up to n pairs
Space: O(1)    sorts in place
"""

def BubbleSort(array):

    for i in range(len(array)):

        for j in range(len(array) - i - 1):
            if array[j] > array[j+1]:
                temp = array[j]
                array[j] = array[j+1]
                array[j+1] = temp

    return array


int_array = [9,8,3,5,1,6,2,4,7]
sortedArray = BubbleSort(int_array)
print(sortedArray)
