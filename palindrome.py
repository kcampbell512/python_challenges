import string

def is_palindrome(s):
    normalized_str = ''.join(char.lower() for char in s if char.isalnum())
    reversed_str = normalized_str[::-1]
    return normalized_str == reversed_str

print(is_palindrome("Racecar"))
print(is_palindrome("Hello"))


