def check_palindrome(string):
    lower_string = string.lower()
    rev_string = lower_string[::-1]

    if lower_string == rev_string:
        print("It's a palindrome.")
    else:
        print("It's not a palindrome.")

string_1 = "Malayalam"
check_palindrome(string_1)

# Checking palindrome.