"""
Recursion: factorial and power

Two functions that solve a problem by calling themselves on a smaller input until
they reach a base case: n! = n * (n-1)! and x^n = x * x^(n-1).

Time:  O(n)  one call per step down to the base case
Space: O(n)  each call waits on the call stack
"""

def factorial(n):

    if n <= 1:
        return 1

    else:
        return n * factorial(n - 1)

print(factorial(6))

def power(x, n):

    if n == 0:
        return 1

    else:
        return x * power(x, n - 1)

print(power(2,3))
