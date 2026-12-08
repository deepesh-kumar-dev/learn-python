def getValueByIndex(index):
    try:
        array = [1,2,3]
        print("Value is", array[index])
        return 1
    except:
        print("Something went wrong")
        return 0;
    finally:
        print("I am finally code and always executed.")

if getValueByIndex(2):
    print("Success")
else:
    print("Error")

print("Something else at the end");