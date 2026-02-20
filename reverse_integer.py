def reverse_num(n):
    rev_num = 0
    while n > 0:
        rev_num = (rev_num * 10) + n % 10
        n = n // 10
    return rev_num

print(reverse_num(5809))

# Reversing an integer without string and list methods.