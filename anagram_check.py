def anagram_check(str_1, str_2):
    sorted_1 = sorted(str_1.lower())
    sorted_2 = sorted(str_2.lower())

    if sorted_1 == sorted_2:
        return True
    else:
        return False

print(anagram_check("Listen", "Silent"))

# Checking anagram words.