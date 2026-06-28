class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary < 0:
            print("Invalid Salary Amount!")
        else:
            self.__salary = salary


emp = Employee("Karan", 50000)

emp.set_salary(-5000)

print(emp.get_salary())