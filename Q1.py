class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity):
        for item in self.items:
            if item.name == name:
                item.quantity += quantity
                return
        self.items.append(Item(name, price, quantity))

    def remove_item(self, name):
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                break

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.price * item.quantity
        return total

    def display_cart(self):
        print("Shopping Cart")
        for item in self.items:
            print(item.name, item.price, item.quantity)
        print("Total Bill =", self.calculate_total())



cart = ShoppingCart()

cart.add_item("Laptop", 5000, 1)

cart.display_cart()