import pytest
from src.solutions.year_2025.day1 import solve_part_1, solve_part_2


testdata = [
    ("""
L250
    """, 1),
]
@pytest.mark.parametrize("input_data, expected", testdata)
def test_day1_part1_example(input_data, expected):
    """
    Tests the Day 1 Part 1 solution against the known example output.
    """
    result = solve_part_1(input_data.strip().splitlines())
    assert result == expected

testdata = [
    ("""
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
""", 6),
    ("""
R1000
""", 10)
]
@pytest.mark.parametrize("input_data, expected", testdata)
def test_day1_part2_example(input_data, expected):
    """
    Tests the Day 1 Part 2 solution against the known example output.
    """
    result = solve_part_2(input_data.strip().splitlines())
    assert result == expected
