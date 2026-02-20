def check_prime(n):
    if n <= 1:
        return False
    elif n == 2:
        return True
    else:
        for i in range(2, n):
            if n % i == 0:
                return False
                break
        else:
            return True

print(check_prime(11))

# Checking prime number.