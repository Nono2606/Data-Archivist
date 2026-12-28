import typing
import sys


class InputError(Exception):
    pass


def archive_text(text: str):
    return "\n".join(ligne + "#" for ligne in text.split("\n"))


def print_error(*args, **kwargs):
    print("[STDERR]", *args, file=sys.stderr, **kwargs)


def main() -> None:
    print("=== Cyber Archives Recovery & Preservation ===")
    text = ""
    try:
        if len(sys.argv) != 2:
            raise InputError(f"Usage: {sys.argv[0]} <file>")
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO = open(sys.argv[1])
        print("---\n")
        text = file.read()
        print(text)
        print("\n---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.")

        if text != "":
            archived = archive_text(text)
            print("---\n")
            print(archived)
            print("\n---")
        sys.stdout.write("Enter new file name (or empty):")
        sys.stdout.flush()
        title = sys.stdin.readline().rstrip("\n")
        if title == "":
            print("Not saving data.")
        else:
            print(f"Saving data to '{title}'")
            with open(title, "w") as f:
                f.write(archived)
            print(f"Data saved in file ’{title}’.")
            f.close()
    except InputError as error:
        print_error(error)
    except FileNotFoundError as error:
        print_error(f"Error opening file '{sys.argv[1]}': {error}")
    except PermissionError as error:
        print_error(f"Error opening file '{sys.argv[1]}: {error}")
    except Exception as error:
        print_error(error)


if __name__ == "__main__":
    main()
