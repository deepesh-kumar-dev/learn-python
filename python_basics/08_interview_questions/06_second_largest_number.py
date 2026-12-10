my_list = list(set([10, 5, 20, 8, 20]))

if len(my_list) < 2:
    print(None)
else:
    # my_list.sort()
    # print(my_list[-2])

    first_largest = None
    second_largest = None
    for item in my_list:
        if first_largest is None:
            first_largest = item
            continue
        elif second_largest is None:
            if item > first_largest:
                second_largest = first_largest
                first_largest = item
            else:
                second_largest = item
            continue
        else:
            if item > first_largest:
                second_largest = first_largest
                first_largest = item
            elif item < first_largest and item > second_largest:
                second_largest = item
    print("Second largest: " + str(second_largest))