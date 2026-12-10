my_string = input("Enter a string: ")

count = {}

for character in my_string:
    if count.get(character, None) == None:
        count[character] = 1
    else:
        count[character] += 1

print(count)