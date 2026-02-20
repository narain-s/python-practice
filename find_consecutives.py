def find_consecutives(lst):
    result = []
    curr_num = lst[0]
    count = 1

    for num in lst[1:]:
        if num == curr_num:
            count += 1
        else:
            result.append((curr_num, count))
            curr_num = num
            count = 1

    result.append((curr_num, count))
    return result

lst_1 = [1, 1, 2, 2, 2, 3, 1, 1, 1, 4, 4]

print(find_consecutives(lst_1))

# Counting consecutive numbers count.