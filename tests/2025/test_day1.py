import pytest
from src.solutions.year_2025.day1 import solve_1

EXAMPLE_INPUT = """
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
"""

@pytest.fixture(scope="module")
def parsed_example_data():
    """
    Provides the parsed list of instructions for all tests in this module.
    """

    return EXAMPLE_INPUT.strip().splitlines()

def test_day1_part1_example(parsed_example_data):
    """
    Tests the Part 1 solution against the known example output.
    """
    result = solve_1(parsed_example_data)
    assert result == 3

