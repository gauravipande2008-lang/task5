class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_grade(self):
        average = sum(self.marks) / len(self.marks)
        if average >= 90:
            return "A"
        elif average >= 75:
            return "B"
        elif average >= 50:
            return "C"
        else:
            return "F"
s1 = Student("Rahul", [85, 90, 78, 92])
print(s1.get_grade())