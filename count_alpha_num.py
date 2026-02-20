def count_alpha_num(string):
    alpha_count = 0
    number_count = 0

    for i in string:
        if i.isalpha():
            alpha_count += 1
        elif i.isnumeric():
            number_count += 1

    print(f"Alphabets: {alpha_count}, Numbers: {number_count}")

str_1 = 'abc6789xyz'

count_alpha_num(str_1)

# Counting alphabets and number in a string.