def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) + shift - shift_base) % 26 + shift_base)
        else:
            result += char
    return result

encrypted_text = caesar_cipher("abc", 3)
print(encrypted_text)

encrypted_text = caesar_cipher("xyz", 2)
print(encrypted_text)

encrypted_text = caesar_cipher("Hello, World!", 5)
print(encrypted_text)

                          