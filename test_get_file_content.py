from functions.get_file_content import get_file_content


def main():
    fname = "lorem.txt"
    li_res = get_file_content("calculator", fname)
    print(f"Result for '{fname}' file:")
    suffix = f'[...File "{fname}" truncated at 10000 characters]'
    if len(li_res) == 10000 + len(suffix) and li_res.endswith(suffix):
        print("   " + "Successfully truncated content!")
    else:
        print("  " + "Error: could not truncate content")

    datasets = [
        ["calculator", "main.py"],
        ["calculator", "pkg/calculator.py"],
        ["calculator", "/bin/cat"],
        ["calculator", "pkg/does_not_exist.py"],
    ]

    for ds in datasets:
        res = get_file_content(*ds)
        name = f"'{ds[1]}'"
        print(f"Result for {name} file:")
        print("  " + "\n  ".join(res.splitlines()))

    # print(info_res)


if __name__ == "__main__":
    main()
