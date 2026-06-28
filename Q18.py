class Profile:
    def __init__(self):
        self.__age = 18

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if 18 <= value <= 100:
            self.__age = value
        else:
            raise ValueError("Age must be between 18 and 100.")


p = Profile()

try:
    p.age = 15
except ValueError as e:
    print(e)