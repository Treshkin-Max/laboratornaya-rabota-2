MAX_VALUE = 10000


def check_coefficients(coefficients):
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")
    if coefficients["A"] == 0 and coefficients["B"] == 0:
        raise ValueError("это не уравнение")


def solve(a, b, c):
    if a == 0:
        return "линейное", None, [-c / b]
    d = b * b - 4 * a * c
    if d > 0:
        root1 = (-b + d ** 0.5) / (2 * a)
        root2 = (-b - d ** 0.5) / (2 * a)
        return "квадратное", d, [root1, root2]
    if d == 0:
        return "квадратное", d, [-b / (2 * a)]
    return "квадратное", d, []
