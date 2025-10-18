import argparse
from tabulate import tabulate
import csv

args = None


def get_report(column1='brand', column2='rating'):
    """функция обрабатывает входящие на скрипт файлы может принимать названия колонок
    выводит в консоль  таблицу среднего значения между двух столбцов второй столбец должен хранить только числа
    """
    data = []
    table = {}

    try:
        for file in args.files:
            with open(file, 'r', encoding='utf-8') as file:
                reader = csv.reader(file)

                headers = next(reader)
                col1 = headers.index(column1)
                col2 = headers.index(column2)
                headers = (headers[col1], headers[col2])

                for row in reader:

                    if row[col1] not in table:

                        table[row[col1]] = [1, float(row[col2])]
                    elif row[col1] in table:
                        table[row[col1]][0] += 1
                        table[row[col1]][1] += float(row[col2])

        for col1, col2 in table.items():
            avg = col2[1] / col2[0]
            data.append((col1, round(avg, 2)))
    except FileNotFoundError as e:
        print('Файл не найден или ошибка в имени')
        return 'Файл не найден или ошибка в имени'
    except Exception as e:
        print(e)
        return str(e)

    else:
        tabl = tabulate(data, headers=headers, tablefmt='orgtbl')
        print(tabl)
        if args.report:
            write_report(args.report,tabl)

        return tabl


def write_report(output_file,tabl):
    """вызывается если передан аргумент для скрипта вызывается в первой функции прнимает имя выходного файла
    печатает таблицу в файл
    """
    if not output_file.endswith('.txt'):
        output_file = output_file + '.txt'

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(tabl)



if __name__ == '__main__':
    # здесь обрабатываю входящие аргументы на файл протестировать не удалось
    parser = argparse.ArgumentParser()

    parser.add_argument('--files', type=str, required=True, nargs='+',
                        help='принимает названия или пути к файлам для создания таблицы')
    parser.add_argument('--report', type=str, help='опциональный создает output файл с переданным именем')
    parser.add_argument('-cl1', type=str, help='задает первый столбец опционально')
    parser.add_argument('-cl2', type=str,
                        help='задает второй столбец обязательно числовой зависит от первого столбца опционально'
                             '')
    args = parser.parse_args()

    if not args.cl1:
        args.cl1 = 'brand'
    if not args.cl2:
        args.cl2 = 'rating'

    tabl = get_report(args.cl1, args.cl2)
