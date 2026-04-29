from functions.run_python_file import run_python_file


def main():
    datasets = [
        ["calculator", "main.py"],
        ["calculator", "main.py", ["3 + 5"]],
        ["calculator", "tests.py"],
        ["calculator", "../main.py"],
        ["calculator", "nonexistent.py"],
        ["calculator", "lorem.txt"],
    ]

    for ds in datasets:
        res = run_python_file(*ds)
        name = f"'{ds[1]}'"
        print(f"Result for {name} file:")
        print("  " + res)


if __name__ == "__main__":
    main()
