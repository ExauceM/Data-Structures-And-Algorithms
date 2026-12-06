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





