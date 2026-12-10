my_string = input("Enter string: ")

my_set = set()

new_string = ""

for i in range(len(my_string)):
    if my_string[i] not in my_set:
        new_string += my_string[i]
        my_set.add(my_string[i])

print(new_string)