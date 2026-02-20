def find_pattern_break(lst):
    n = len(lst)

    try:
        second_start = lst.index(lst[0], 1)
    except ValueError:
        return -1

    pattern = lst[:second_start]
    pattern_len = len(pattern)

    for i in range(n):
        expected = pattern[i % pattern_len]
        if lst[i] != expected:
            return i

    return -1

lst1 = [1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 7]
print(find_pattern_break(lst1))

# Analyse the repeating pattern in a list and return the index where the pattern breaks.