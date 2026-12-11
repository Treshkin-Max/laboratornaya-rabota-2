import math

MAX_TERMS = 10000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100000


def sign(n):
    return 1 if n % 2 == 1 else -1


def term_sqplus(n):
    return sign(n) / (n * n + 1)


def term_third(n):
    return sign(n) / (3 * n)


FORMULAS = {
    "sqplus": (term_sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
    "third": (term_third, "S = 1/3 - 1/6 + 1/9 - 1/12 + ..."),
}


def sum_by_terms(term, count):
    result = 0.0
    for n in range(1, count + 1):
        result += term(n)
    return result


def sum_by_eps(term, eps):
    result = 0.0
    for n in range(1, MAX_ITERATIONS + 1):
        value = term(n)
        result += value
        if abs(value) < eps:
            return result, n
    raise ValueError("точность не достигнута")
