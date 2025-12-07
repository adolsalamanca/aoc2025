import pytest

from src.solutions.year_2025.day2 import solve_part_1, ProductChecker


def test_day2_part1_example():
    """
    Tests the Day 2 Part 1 solution against the known example output.
    """
    data = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862"
    result = solve_part_1(list(data.strip().splitlines()))
    
    assert result == 1227775554

testdata = [
    (11,22,[11,22]),
    (38593858,38593860,[38593859]),
]
@pytest.mark.parametrize("range_from, range_to, expected", testdata)
def test_product_checker_repeated_once(range_from, range_to, expected):
    c = ProductChecker(range_from,range_to)
    result = c.find_repeated_twice()

    assert result == expected

testdata = [
    (998,1012,[999,1010]),
    (2121212120,2121212122,[2121212121]),
    (824824823,824824825,[824824824]),
    (565655,565657,[565656]),
]
@pytest.mark.parametrize("range_from, range_to, expected", testdata)
def test_product_checker_repeated_any(range_from, range_to, expected):
    c = ProductChecker(range_from,range_to)
    result = c.find_repeated_any()

    assert result == expected
