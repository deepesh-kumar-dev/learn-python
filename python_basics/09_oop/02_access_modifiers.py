class Account:
    def __init__(self):
        self.owner = "Deepesh"
        self._balance = 1000
        self.__pin = 1234

a = Account()
print(a.owner)
print(a._balance)
print(a.__pin)