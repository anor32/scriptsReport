import argparse
from tabulate import tabulate


parser =argparse.ArgumentParser()

parser.add_argument('--files', type=str, required=True, nargs='+', help='Принимает список файлов')
parser.add_argument('--report', type=str,  nargs='+', help='название для отчета')
args=parser.parse_args()
print(args.files,args.report)

# data = [ ["Alice", 24, "Engineer"], ["Bob", 32, "Doctor"], ["Charlie", 28, "Designer"] ]

# headers = ["Name", "Age", "Profession"]

# print(tabulate(data, headers=headers))