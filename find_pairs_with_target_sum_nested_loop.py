def find_pairs_nested_loop(lst, target):
    main_list = lst.copy()
    result_set = set()

    for i in lst:
        for j in lst:
            if i + j == target:
                result = (i, j)
                if i in main_list:
                    main_list.remove(i)
                result_set.add(result)

    return list(result_set)

lst1 = [2, 1, 5, 7, -1, 4]
target1 = 6

print(find_pairs_nested_loop(lst1, target1))

# Finding all unique pairs of numbers in a list that add up to a given target using nested looping.