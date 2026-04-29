from functions.get_files_info import get_files_info


def main():
    datasets = [
        ["calculator"],
        ["calculator", "pkg"],
        ["calculator", "/bin"],
        ["calculator", "../"]
    ]

    for ds in datasets:
      res = get_files_info(*ds)
      name = f"'{ds[1]}'" if len(ds) > 1 and ds[1] is not None else "current"
      print(f'Result for {name} directory:')
      print("  " + "\n  ".join(res.splitlines()))
    
if __name__ == "__main__":
    main()