def print_elements(element):
    if isinstance(element, int):
        print(element)
    elif isinstance(element, list):
        for sub_element in element:
            print_elements(sub_element)

mixed_list = [1, [2, 3, [4, 5]], 6, [7, [8, 9]], 10]
print_elements(mixed_list)

# Printing the elements separately for mixed list having any depths.