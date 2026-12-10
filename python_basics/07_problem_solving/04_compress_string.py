# Common interview question; string building with join

my_string = input("Enter your string: ")

def string_compressor(string):
    if not string:
        return ""
    updated_string = []
    count = 1
    for i in range(1, len(string)):
        if string[i] == string[i - 1]:
            count += 1
        else:
            updated_string.append(string[i - 1] + str(count))
            count = 1
    updated_string.append(string[-1] + str(count))
    return "".join(updated_string)

print(string_compressor(my_string))
