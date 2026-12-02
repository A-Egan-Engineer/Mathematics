
class QuadraticFormula:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def calculate(self):
        discriminant = self.b ** 2 - 4 * self.a * self.c
        if discriminant < 0:
            return "No real roots"
        elif discriminant == 0:
            root = -self.b / (2 * self.a)
            return f"One real root: {root}"
        else:
            root1 = (-self.b + discriminant ** 0.5) / (2 * self.a)
            root2 = (-self.b - discriminant ** 0.5) / (2 * self.a)
            return f"Two real roots: {root1} and {root2}"