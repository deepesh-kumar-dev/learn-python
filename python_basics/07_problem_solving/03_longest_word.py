# split(), max(key=len)

my_string = input("Enter a string: ")
words = my_string.split()
longest_word = max(words, key=len)
print("The longest word in the string is:", longest_word)