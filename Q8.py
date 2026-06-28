class Engine:
    def engine_info(self):
        return "Gasoline Engine"


class ElectricMotor:
    def motor_info(self):
        return "Electric Motor"


class HybridCar(Engine, ElectricMotor):
    def get_power_source(self):
        return f"This car runs on {self.engine_info()} and {self.motor_info()}."


# Example Input
car = HybridCar()

print(car.get_power_source())