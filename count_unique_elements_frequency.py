def count_unique_elements_frequency(lst):
    e_dict = {}

    for i in lst:
        if i in e_dict.keys():
            continue
        else:
            e_dict[i] = lst.count(i)

    print(e_dict)

nl = [1, 2, 3, 4, 3, 2, 3, 2, 1, 7, 8, 8, 9, 9, 9, 9, 0, 8, 8, 7]

count_unique_elements_frequency(nl)

# Finding how many times each unique entry is present in an array.