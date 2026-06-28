class Device:
    def __init__(self, brand):
        self.brand = brand
        self.status = "OFF"

    def turn_on(self):
        self.status = "ON"

    def turn_off(self):
        self.status = "OFF"


class SmartLight(Device):
    def __init__(self, brand, brightness):
        super().__init__(brand)
        self.brightness = brightness


# Example Input
light = SmartLight("Philips", 80)

light.turn_on()

print(light.brand, light.status, light.brightness)