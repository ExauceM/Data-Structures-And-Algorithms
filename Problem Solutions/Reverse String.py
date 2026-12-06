"""
Reverse a string

Builds a list of the characters in reverse order, then joins them into a new string.

Time:  O(n^2)  inserting near the front of a list and joining with += are O(n) each
Space: O(n)    the list and the result string
"""

def string_reverse(string):
    """This is a function that reverses a string. It runs on O(n*n) time and O(n) space."""
    i = -1
    array = []
    result = ""

    for s in string:
        array.insert(i, s)
        i -= 1

    for char in array:
        result += char

    return result

print(string_reverse("The oak from stats honours."))
