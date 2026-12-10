# sorted() vs Counter, time complexity
my_string = input("Enter a string: ")
# Using sorted() to count character frequencies
sorted_chars = sorted(my_string)
char_count_sorted = {}
for char in sorted_chars:
    if char in char_count_sorted:
        char_count_sorted[char] += 1
    else:
        char_count_sorted[char] = 1

print("Character frequencies (using sorted()):")
for char, count in char_count_sorted.items():
    print(f"'{char}': {count}")