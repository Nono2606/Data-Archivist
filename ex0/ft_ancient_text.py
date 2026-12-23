import typing
import sys


class InputError(Exception):
    pass


def main() -> None:
    print("=== Cyber Archives Recovery ===")
    try:
        if len(sys.argv) != 2:
            raise InputError(f"Usage: {sys.argv[0]} <file>")
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO = open(sys.argv[1])
        print("---\n")
        print(file.read())
        print("\n---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.")
    except InputError as error:
        print(error)
    except FileNotFoundError as error:
        print(f"Error opening file '{sys.argv[1]}':", error)
    except PermissionError as error:
        print(f"Error opening file '{sys.argv[1]}:", error)
    except Exception as error:
        print(error)


if __name__ == "__main__":
    main()
