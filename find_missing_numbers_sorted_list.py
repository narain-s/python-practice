def missing_num(lst):
    result = []
    for i in range(lst[0], lst[-1]):
        if i not in lst:
            result.append(i)
    print(result)

list_1 = [3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 16, 17, 20]
missing_num(list_1)

# Finding missing numbers in a sorted list.