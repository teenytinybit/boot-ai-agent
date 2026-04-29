from functions.write_file import write_file


def main():
    datasets = [
        ["calculator", "lorem.txt", "wait, this isn't lorem ipsum"],
        ["calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
        ["calculator", "/tmp/temp.txt", "this should not be allowed"],
    ]

    for ds in datasets:
        res = write_file(*ds)
        name = f"'{ds[1]}'"
        print(f"Result for {name} file:")
        print("  " + res)


if __name__ == "__main__":
    main()
