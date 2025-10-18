import pytest
from unittest.mock import patch
from doreport import get_report
import tempfile

tabl = '''| brand   |   rating |
|---------+----------|
| apple   |      4.8 |
| samsung |      4.5 |
| xiaomi  |      4.6 |'''


def environment_for_tests():
    content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6
iphone 14,apple,799,4.7
galaxy a54,samsung,349,4.2
"""

    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.csv') as file:
        file.write(content)
        return file.name


def test_get_report():

    test_file = environment_for_tests()
    with patch('doreport.args') as mock_args:
        mock_args.files = [test_file]


        assert get_report() == tabl

def test_get_report_exceptions():
    with patch('doreport.args') as mock_args:
        mock_args.files = ['not_exits.csv']

        result = get_report()

        assert result == 'Файл не найден или ошибка в имени'
    result = get_report()
    assert result == "'NoneType' object has no attribute 'files'"


def test_write_report():
    with patch('doreport.args') as mock_args:
        mock_args.files = ['test.csv']
        mock_args.report = 'output'

        result = get_report()
        assert result == tabl
