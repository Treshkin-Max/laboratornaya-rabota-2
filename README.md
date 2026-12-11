# Лабораторная работа № 2 — «Обработка числовых рядов»

Консольное приложение на Python 3.12+. Новые библиотеки устанавливать не нужно.

## Запуск
Откройте терминал VS Code в папке проекта и выполняйте команды:

```bash
python mathtool.py --help
python mathtool.py solve -a 1 -b -3 -c 2
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

Для команды `stats` без файла числа вводятся через пробел или перевод строки.
В Windows завершите ввод сочетанием Ctrl+Z, затем Enter.

## Структура
- `mathtool.py` — точка входа и обработчики команд;
- `cli.py` — настройка argparse;
- `calc/equation.py` — решение уравнения;
- `calc/stats.py` — чтение чисел и статистические показатели;
- `calc/series.py` — сумма рядов;
- `calc/integration.py` — численное интегрирование;
- `numbers.txt` — пример данных;
- `tests.txt` — примеры проверок.

## Проверка
Запустите команды из `tests.txt` и сравните результаты с ожидаемыми значениями.
