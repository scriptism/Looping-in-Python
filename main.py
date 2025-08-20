word = 'banana'
count = 0
for letter in word:
    if letter == 'a':
        count += 1
print(f"The letter 'a' appears {count} times in the word '{word}'.")

sentence = "The quick brown fox jumps over the lazy dog."
vowel_count = 0
for letter in sentence:
    if letter in 'aeiouAEIOU':
        vowel_count += 1
print(f"There are {vowel_count} vowels in the sentence: '{sentence}'.")

consonant_count = 0
for letter in sentence:
    if letter in 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ':
        consonant_count += 1
print(f"There are {consonant_count} consonants in the sentence: '{sentence}'.")