def find_pairs_with_target_sum(lst, target):
    covered = set()
    pairs = set()

    for i in lst:
        j = target - i
        if j in covered:
            pairs.add((min(i, j), max(i, j)))
        covered.add(i)

    return list(pairs)

lst1 = [2, 1, 5, 7, -1, 4]
target1 = 6

print(find_pairs_with_target_sum(lst1, target1))

# Finding all unique pairs of numbers in a list that add up to a given target.