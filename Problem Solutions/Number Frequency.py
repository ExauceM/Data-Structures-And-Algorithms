"""
Number frequency

Counts how often each number appears, using a dictionary (hash map) from value to count.

Time:  O(n)  one pass; each dictionary lookup is O(1) on average
Space: O(n)  up to one entry per distinct value
"""

def number_frequency(array):
    """
    This is a function which counts the frequency of numbers in an array.
    It works on O(n) time complexity and O(n) space complexity.
    """
    hash_set = {}

    for i in range(len(array)):
        if array[i] not in hash_set:
            hash_set[array[i]] = 1

        else:
            hash_set[array[i]] += 1

    return hash_set

int_array = [2, 3, 1, 2, 2, 3, 4, 5, 5, 10, 3453, 77, 5, 5, 5, 4, 4]
print(number_frequency(int_array))
