def factorial_rec(n):
    if n == 0 or n == 1:
        return 1
    else:
        res = n * factorial_rec(n - 1)
        return res

print(factorial_rec(3))

# Finding factorial using recursion.