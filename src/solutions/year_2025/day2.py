import string


def solve_part_1(input_data: list[str]):
    """Solution for Advent of Code year_2025, Day 2 Part1"""
    product_ranges = input_data[0].split(",")
    wrong_products = []
    for line in product_ranges:
        full_range = line.split("-")
        if len(full_range) != 2:
            raise Exception(f"Invalid range: {line}")
        c = ProductChecker(int(full_range[0]), int(full_range[1]))
        product_ids = c.run_repeated_once()
        if product_ids:
            wrong_products.extend(product_ids)

    sum_products = 0
    for p in wrong_products:
        sum_products += p

    return sum_products

def solve_part_2(input_data):
    """Solution for Advent of Code year_2025, Day 2 Part2"""
    print("Hello from day 2 p2!")
    return 0


class ProductChecker:
    """Represent a range of numbers"""
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def run_repeated_once(self):
        finds = []
        for i in range(int(self.start), int(self.end)+1):
            l = (len(str(i)))
            if l % 2 == 0:
                first = str(i)[:int(l/2)]
                last = str(i)[int(l/2):]
                if first == last:
                    finds.append(i)
        return finds

    def run_second(self):
        finds = []
        # for i in range(int(self.start), int(self.end)+1):

        return finds