
def solve_part_1(input_data: list[str]):
    """Solution for Advent of Code year_2025, Day 2 Part1"""
    product_ranges = input_data[0].split(",")
    wrong_products = []
    for line in product_ranges:
        full_range = line.split("-")
        if len(full_range) != 2:
            raise Exception(f"Invalid range: {line}")
        c = ProductChecker(int(full_range[0]), int(full_range[1]))
        product_ids = c.find_repeated_twice()
        if product_ids:
            wrong_products.extend(product_ids)

    sum_products = 0
    for p in wrong_products:
        sum_products += p

    return sum_products

def solve_part_2(input_data):
    """Solution for Advent of Code year_2025, Day 2 Part2"""
    product_ranges = input_data[0].split(",")
    wrong_products = []
    for line in product_ranges:
        full_range = line.split("-")
        if len(full_range) != 2:
            raise Exception(f"Invalid range: {line}")
        c = ProductChecker(int(full_range[0]), int(full_range[1]))
        product_ids = c.find_repeated_any()
        if product_ids:
            wrong_products.extend(product_ids)

    sum_products = 0
    for p in wrong_products:
        sum_products += p

    return sum_products

class ProductChecker:
    """Represent a range of numbers"""
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def find_repeated_twice(self) -> list[int]:
        finds = []
        for i in range(int(self.start), int(self.end)+1):
            str_len = (len(str(i)))
            if str_len % 2 == 0:
                first = str(i)[:int(str_len/2)]
                last = str(i)[int(str_len/2):]
                if first == last:
                    finds.append(i)
        return finds

    def find_repeated_any(self) -> list[int]:
        finds = []
        for i in range(self.start, self.end + 1):
            s = str(i)
            length = len(s)

            # Let's test all variations of repetition that we could find.
            for pattern_len in range(1, length):
                if length % pattern_len == 0:
                    pattern = s[:pattern_len] # We get the pattern string to make a string multiplication here
                    if pattern * (length // pattern_len) == s: # i.e. check if "56" * (6 // 2) == "565656" )
                        finds.append(i)
                        break  # Found a repetition, no need to check other patterns

        return finds
