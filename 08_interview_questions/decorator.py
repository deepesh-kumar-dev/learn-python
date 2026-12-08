# def say_hello():
#     print("Hello")


# def my_decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper


# # @my_decorator
# # def say_hello():
# #     print("Hello")


# say_hello = my_decorator(say_hello)


# say_hello()



def repeat(times):
    def my_decorator(func):
        def wrapper():
            for _ in range(times):
                func()
        return wrapper
    return my_decorator

@repeat(3)
def say_hello():
    print("Hello")

say_hello()