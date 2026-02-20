def flatten_list(nested_list):
    flat_list = []
    for i in nested_list:
        if isinstance(i, list):
            flat_list.extend(flatten_list(i))
        else:
            flat_list.append(i)
    return flat_list

n_list = [1, [2, [3, 4], 5], 6, [7, [8, 9]]]

print(flatten_list(n_list))

# Flatten a nested list.