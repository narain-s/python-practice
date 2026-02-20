def find_max(lst):
    res = lst[0]
    for i in lst:
        if i > res:
            res = i
    print(res)

list_1 = [2, 3, 4, 6, 9, 12, 17, 25, 34]
find_max(list_1)

# Finding maximum value in a list without using max.