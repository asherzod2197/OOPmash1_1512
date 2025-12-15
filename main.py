class Store:
    def __init__(self, name, location, products):
        self.name = name
        self.location = location
        self.products = [products]

    def addProduct(self, product):
        self.products.append(product)

    def info(self):
        return f"Name: {self.name}, Location: {self.location}, Products: {self.products}"


magnit = Store("Magnit", "Muhabbat m.", "Suv")
print(magnit.info())

magnit.addProduct("Meva")
print(magnit.info())
