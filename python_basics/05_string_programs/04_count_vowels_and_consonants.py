my_string = input("Enter a string: ")

vowels = 0
consonants = 0

for char in my_string:
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels += 1
        else:
            consonants += 1

print("The number of vowels in the string is:", vowels)
print("The number of consonants in the string is:", consonants)