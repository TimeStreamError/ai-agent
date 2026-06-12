from functions.get_file_contents import get_file_content

def process_test(dir: str, file: str) -> None:
    results = get_file_content(dir, file)
    if results[0:7] == "Error: ":
        print(results)
    elif len(results) < 10_000:
        print(results)
    else:
        print(f"{file} length: {len(results)}")
        print(f"{file} truncated: {'truncated' in results}")


results = process_test("calculator", "lorem.txt")
results = process_test("calculator", "main.py")
results = process_test("calculator", "pkg/calculator.py")
results = process_test("calculator", "/bin/cat")
results = process_test("calculator", "pkg/does_not_exist.py")
