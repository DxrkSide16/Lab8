import string

text = input().lower()
alphabet = set(string.ascii_lowercase)
is_pangram = alphabet.issubset(set(text))

print(is_pangram)