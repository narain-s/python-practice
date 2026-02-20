def find_largest_two(lst):
    first, second = float('-inf'), float('-inf')

    for num in lst:
        if num > first:
            second = first
            first = num
        elif num > second:
            second = num

    return first, second

numbers = [10, 20, 5, 8, 70, 30]

print(find_largest_two(numbers))

# Find the largest two numbers in a list using algorithm.