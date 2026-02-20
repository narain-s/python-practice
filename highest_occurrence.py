def highest_occurence(list):
    return max(list, key=list.count)

list_1 = [1, 2, 3, 4, 4, 2, 2, 2, 5, 4, 4, 5, 7, 8, 8, 9, 4, 5, 1, 6]

print(highest_occurence(list_1))

# Finding the element which has the highest occurrence in an array using key parameter.