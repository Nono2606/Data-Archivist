import typing
import sys


class InputError(Exception):
    pass


def archive_text(text: str):
    return "\n".join(ligne + "#" for ligne in text.split("\n"))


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

        title = input("Enter new file name (or empty):")
        if title == "":
            print("Not saving data.")
        else:
            print(f"Saving data to '{title}'")
            with open(title, "w") as f:
                f.write(archived)
            print(f"Data saved in file ’{title}’.")
            f.close()
    except InputError as error:
        print(error, file=sys.stderr)
    except FileNotFoundError as error:
        print(f"Error opening file '{sys.argv[1]}': {error}", file=sys.stderr)
    except PermissionError as error:
        print(f"Error opening file '{sys.argv[1]}: {error}", file=sys.stderr)
    except Exception as error:
        print(error, file=sys.stderr)


if __name__ == "__main__":
    main()
