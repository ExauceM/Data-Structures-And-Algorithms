"""
Interpolation search

Searches a sorted array by estimating where the target should be from its value,
rather than always checking the middle. Works best when values are evenly spread.

Time:  O(log log n) average for evenly spread values, O(n) worst case
Space: O(1)  only a few index variables
"""

def InterpolationSearch(array, num):

    low = 0
    high = len(array) - 1

    while num >= array[low] and num <= array[high] and low <= high:

        probe = low + (num - array[low]) * (high - low) // (array[high] - array[low])
        print(f"Current probe: {array[probe]}")

        if array[probe] < num:
            low = probe + 1

        elif array[probe] > num:
            high = probe - 1

        else:
            return probe

    return -1

int_array = []
for i in range(10000):
    int_array.insert(i, i)
    i += 1

index_search = InterpolationSearch(int_array, 9876)

if index_search == -1:
    print("Element not in array.")
else:
    print(f"Element found at index: {index_search}")

#print(int_array)
