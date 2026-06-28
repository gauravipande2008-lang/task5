class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )


c1 = ComplexNumber(2, 4)
c2 = ComplexNumber(1, 3)

res = c1 + c2

print(f"{res.real} + {res.imaginary}i")