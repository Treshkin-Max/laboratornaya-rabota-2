import math
import sys

MAX_COUNT = 20
MAX_ABS = 10000


def read_numbers(path=None):
    source = open(path, encoding="utf-8-sig") if path else sys.stdin
    try:
        values = []
        for line in source:
            for word in line.split():
                try:
                    value = float(word)
                except ValueError:
                    raise ValueError(f"{word} не является числом")
                if not math.isfinite(value):
                    raise ValueError(f"{word} не является конечным числом")
                values.append(value)
    finally:
        if path:
            source.close()

    if not values:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError("чисел больше 20")
    for value in values:
        if abs(value) > MAX_ABS:
            raise ValueError("значение вне допустимого диапазона")
    return values


def total(values):
    result = 0.0
    for value in values:
        result += value
    return result


def mean(values):
    return total(values) / len(values)


def square_sum(values):
    result = 0.0
    for value in values:
        result += value ** 2
    return result


def quadratic_mean(values):
    return math.sqrt(square_sum(values) / len(values))


def squared_deviations(values):
    average = mean(values)
    result = 0.0
    for value in values:
        result += (value - average) ** 2
    return result


def variance(values):
    return squared_deviations(values) / len(values)


def standard_error_n(values):
    return math.sqrt(variance(values))


def standard_deviation(values):
    if len(values) < 2:
        return None
    return math.sqrt(squared_deviations(values) / (len(values) - 1))


def minimum(values):
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result


def maximum(values):
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result


def positive_count(values):
    result = 0
    for value in values:
        if value > 0:
            result += 1
    return result


def negative_count(values):
    result = 0
    for value in values:
        if value < 0:
            result += 1
    return result


REPORT = [
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", square_sum, ".3f"),
    ("Ср. кв.", quadratic_mean, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", standard_error_n, ".3f"),
    ("Станд. откл.", standard_deviation, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", positive_count, "d"),
    ("Отрицательных", negative_count, "d"),
]
