def secure_archive(name: str, option: int, to_write: str) -> tuple[bool, str]:
    try:
        text: str = ""
        success: bool = True
        match option:
            case 0:
                with open(name) as file:
                    text = file.read()
                    file.close()
            case 1:
                with open(name, "w") as file:
                    file.write(to_write)
                    text = "Content successfully written to file"
                    file.close()
            case _:
                raise Exception(f"Error - option does not exist {option}")
    except FileNotFoundError as error:
        text = f"{error}"
        success = False
    except PermissionError as error:
        text = f"{error}"
        success = False
    except Exception as error:
        text = f"{error}"
        success = False
    return (success, text)


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using ’secure_archive’ to read from a nonexistent file:", end="")
    print(secure_archive("/not/existing/file", 0, ""), "\n")
    print("Using ’secure_archive’ to read from an inaccessible file:", end="")
    print(secure_archive("/etc/suddoers.d/log", 0, ""), "\n")
    print("Using ’secure_archive’ to read from a regular file:", end="")
    file: tuple[bool, str] = secure_archive("file", 0, "")
    print(file, "\n")
    print("Using ’secure_archive’ to write previous content to a new file:")
    print(secure_archive("oui.txt", 1, file[1]))


if __name__ == "__main__":
    main()
