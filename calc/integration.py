import math

MAX_STEPS = 100000


def ratio(x):
    return x / (x + 1)


def root(x):
    return math.sqrt(x * x + 1)


FUNCTIONS = {
    "ratio": (ratio, "F(x) = x / (x + 1)", 0.0, 20.0, False, False),
    "root": (root, "F(x) = √(x² + 1)", -5.0, 5.0, True, True),
}


def integrate(function, start, end, steps):
    width = (end - start) / steps
    result = 0.0
    for index in range(steps):
        x = start + index * width
        result += function(x) * width
    return result
