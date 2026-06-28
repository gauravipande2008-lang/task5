class Software:
    def __init__(self, product_key):
        self.__product_key = product_key
        self.is_activated = False

    def activate(self, key):
        if key == self.__product_key:
            self.is_activated = True


app = Software("KEY-99A1")

app.activate("KEY-0000")
print(app.is_activated)

app.activate("KEY-99A1")
print(app.is_activated)