class FileParser:
    @staticmethod
    def read(filename):
        try:
            with open(filename) as f:
                return f.readlines()
        except FileNotFoundError:
            print(f"Error: File not found at {filename}")
            return []