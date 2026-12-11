import argparse
from calc import series, integration


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False
    )
    commands = parser.add_subparsers(dest="command")

    solve = commands.add_parser("solve", help="решение квадратного или линейного уравнения",
                                 allow_abbrev=False)
    solve.add_argument("-a", type=int, help="коэффициент A")
    solve.add_argument("-b", type=int, help="коэффициент B")
    solve.add_argument("-c", type=int, help="коэффициент C")

    stat = commands.add_parser("stats", help="показатели числовой последовательности",
                               allow_abbrev=False)
    stat.add_argument("--input", help="файл с числами; без параметра читается стандартный ввод")

    ser = commands.add_parser("series", help="сумма знакочередующегося ряда",
                               allow_abbrev=False)
    ser.add_argument("--func", required=True, choices=sorted(series.FORMULAS),
                     help="название ряда")
    group = ser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="количество слагаемых")
    group.add_argument("--eps", type=float, help="точность суммирования")

    integ = commands.add_parser("integrate", help="численное интегрирование",
                                allow_abbrev=False)
    integ.add_argument("--func", required=True, choices=sorted(integration.FUNCTIONS),
                       help="подынтегральная функция")
    integ.add_argument("--from", dest="start", type=float, required=True,
                       help="нижний предел")
    integ.add_argument("--to", type=float, required=True, help="верхний предел")
    integ.add_argument("--steps", type=int, required=True, help="количество прямоугольников")
    return parser
