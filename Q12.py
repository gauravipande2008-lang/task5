class SpecialString:
    def __init__(self, text):
        self.text = text

    def __mul__(self, n):
        return "-".join([self.text] * n)


s = SpecialString("AI")

print(s * 3)