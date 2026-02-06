text = "Python is awesome"
set_vowel = {'a', 'e', 'i', 'o', 'u'}

vowel_count = 0
for char in text.lower():
    if char in set_vowel:
        vowel_count += 1
print("Number of vowels:", vowel_count)