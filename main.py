import argparse
import importlib
from src.utils.parse import FileParser


def main():
    parser = argparse.ArgumentParser(
        prog='ProgramName',
        description='What the program does',
        epilog='Text at the bottom of help')

    # year and day defaults to year_2025 and 1
    parser.add_argument('-y', '--year', default=2025, type=int)
    parser.add_argument('-d', '--day', default=1, type=int)
    parser.add_argument('-p', '--part', default=1, type=int)
    args = parser.parse_args()

    if args.year != 2025:
        raise Exception('currently only year year_2025 solutions are supported, {} specified'.format(args.year))

    if args.day > 31:
        raise Exception('advents of code have never more than 31 days, {} specified'.format(args.day))

    if args.part not in [1, 2]:
        raise Exception('advents of code exercises have parts 1 and 2 only, {} specified'.format(args.part))

    module_path = 'src.solutions.year_{}.day{}'.format(args.year, args.day)
    solution_module = importlib.import_module(module_path)

    input_file = 'src/input/year_{}/day{}.txt'.format(args.year, args.day)
    day_input = FileParser.read(input_file)
    solution_part_chosen = 'solve_part_{}'.format(args.part)

    func_part_chosen = getattr(solution_module, solution_part_chosen)
    result = func_part_chosen(day_input)

    print("Result of AOC Year{}, Day{}, part{}: {}".format(args.year, args.day, args.part, result))

if __name__ == "__main__":
    main()
