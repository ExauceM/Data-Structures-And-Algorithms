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

