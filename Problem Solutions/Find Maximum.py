"""
Find the maximum

Scans the array once, keeping the largest value seen so far.

Time:  O(n)  one pass
Space: O(1)  one extra variable
"""

def find_max(array):
    """This is a function which finds the maximum number in an array. It works in O(n) time and O(1) space."""
    max_num = array[0]
    for i in range(len(array)):
        if max_num <= array[i]:
            max_num = array[i]
    return max_num

int_array = [5, 2, 8, 4, 1, 3, 6, 109, 22, 56, 21, 70004, 5463, 435472, 6748732, 456354, 32989427]
print(find_max(int_array))
