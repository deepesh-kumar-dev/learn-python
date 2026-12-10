class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(self.name, self.price)

p = Product("Shoes", 500)
p.show()


class DigitalProduct(Product):
    def __init__(self, name, price, file_size):
        super().__init__(name, price)
        self.file_size = file_size

    def show(self):
        print(self.name, self.price, self.file_size)

d = DigitalProduct("Ebook", 200, "5MB")
d.show()