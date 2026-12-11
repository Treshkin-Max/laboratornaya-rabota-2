import sys
from cli import build_parser
from calc import equation, stats, series, integration


def handle_solve(args):
    if args.a is None and args.b is None and args.c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    elif args.a is None or args.b is None or args.c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")
    else:
        a, b, c = args.a, args.b, args.c

    equation.check_coefficients({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)
    print("Уравнение", kind)
    if d is not None:
        print(f"Дискриминант: {d}")
    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0


def handle_stats(args):
    values = stats.read_numbers(args.input)
    print(f"Количество: {len(values)}")
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0


def handle_series(args):
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        if not 1 <= args.terms <= series.MAX_TERMS:
            raise ValueError("количество слагаемых вне диапазона")
        total = series.sum_by_terms(term, args.terms)
        count = args.terms
    else:
        if not (series.math.isfinite(args.eps) and 0 < args.eps <= series.MAX_EPS):
            raise ValueError("точность вне диапазона")
        total, count = series.sum_by_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.4f}")
    return 0


def handle_integrate(args):
    function, formula, low, high, left_open, right_open = integration.FUNCTIONS[args.func]
    if not 1 <= args.steps <= integration.MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")
    if not (integration.math.isfinite(args.start) and integration.math.isfinite(args.to)):
        raise ValueError("пределы должны быть конечными числами")
    if args.start >= args.to:
        raise ValueError("начальный предел не меньше конечного")
    left_ok = args.start > low if left_open else args.start >= low
    right_ok = args.to < high if right_open else args.to <= high
    if not (left_ok and right_ok):
        raise ValueError("предел вне промежутка")
    result = integration.integrate(function, args.start, args.to, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
}


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
