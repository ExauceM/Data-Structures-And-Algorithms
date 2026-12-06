def remove_duplicates(array):
    """
    This is a function that removes duplicates from an array.
    It works on O(n) time complexity and O(n + m) space complexity.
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











