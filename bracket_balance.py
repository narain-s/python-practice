def bracket_balance(g_string):
    bracket_list = []
    bracket_dict = {')': '(', '}': '{', ']': '['}

    for char in g_string:
        if char in '({[':
            bracket_list.append(char)
        elif char in ')}]':
            if not bracket_list or bracket_list.pop() != bracket_dict[char]:
                return False

    return len(bracket_list) == 0

print(bracket_balance('()[]{}'))

# Checking whether the brackets are closed properly or not.