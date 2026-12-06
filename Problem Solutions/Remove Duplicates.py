"""
Remove duplicates

Builds a new list, adding each value only if it is not already in the list.
Keeps the original order.

Time:  O(n^2)  'not in new_array' scans the list each time (a set would make this O(n))
Space: O(n)    the new list
"""

def remove_duplicates(array):
    """
    This is a function that removes duplicates from an array.
    It works in O(n^2) time and O(n) space.
    """
    new_array = []
    j = 0
    for i in array:
        if i not in new_array:
            new_array.insert(j, i)
            j += 1
    return new_array

int_array = [2, 2, 2, 3, 4, 5, 6, 4, 5, 5, 6, 3, 3, 10, 34353]
print(remove_duplicates(int_array))
