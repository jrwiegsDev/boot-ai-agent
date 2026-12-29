import textwrap

from functions.get_files_info import get_files_info


def print_result(label: str, directory: str) -> None:
    result = get_files_info("calculator", directory)
    indent = "    " if result.startswith("Error:") else "  "

    print(f"Result for {label} directory:")
    print(textwrap.indent(result, indent))


def main() -> None:
    print_result("current", ".")
    print_result("'pkg'", "pkg")
    print_result("'/bin'", "/bin")
    print_result("'../'", "../")


if __name__ == "__main__":
    main()
