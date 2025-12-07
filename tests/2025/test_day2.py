import pytest
from src.solutions.year_2025.day2 import solve_part_1, solve_part_2, ProductChecker

def test_day2_part1_example():
    """
    Tests the Day 2 Part 1 solution against the known example output.
    """
    data = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862"
    result = solve_part_1(data.splitlines())
    
    assert result == 1227775554

testdata = [
    (11,22,[11,22]),
    (38593858,38593860,[38593859]),
]
@pytest.mark.parametrize("range_from, range_to, expected", testdata)
def test_product_checker_repeated_once(range_from, range_to, expected):
    c = ProductChecker(range_from,range_to)
    result = c.run_repeated_once()

    assert expected == result
