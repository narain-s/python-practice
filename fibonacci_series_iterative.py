def fibonacci_iterative(n):
    a, b = 0, 1
    result = []

    while n > 0:
        result.append(a)
        a, b = b, a + b
        n -= 1

    return result

print(fibonacci_iterative(10))

# Fibonacci series using Python.