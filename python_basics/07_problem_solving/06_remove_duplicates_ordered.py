# dict.fromkeys(), set vs order

def remove_duplicates_loop(items: list) -> list:
    unique_list =[]
    for item in items:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

def remove_duplicates_fromkeys(items: list) -> list:
    return list(dict.fromkeys(items).keys())

if __name__ == "__main__":
    data = [5, 3, 5, 8, 3, 1]
    print(remove_duplicates_loop(data))
    print(remove_duplicates_fromkeys(data))
    print(data)   # check that the original list is unchanged