from aocd import get_data
import argparse # To parse arguments via CLI

import aocd

def main():

    session: str = "53616c7465645f5fab2f54dc55652bba37d701f14ed8d54819ce0dd19d72a5af63d69748709ce782455f98b96dbeb438b880a62817e6052b53c9759da5b54acc"
    data = get_data(session=session, day=1, year=2025)
    print("Hello from adventofcode2025!")
    print(data)


if __name__ == "__main__":
    main()
