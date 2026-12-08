class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(self.name, self.price)

p = Product("Shoes", 500)
p.show()