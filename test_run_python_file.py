from functions.run_python_file import run_python_file

def process_python_file(dir: str, file: str, args: list[str] | None = None) -> str:
    result = run_python_file(dir, file, args)
    print(result)

process_python_file("calculator", "main.py")
process_python_file("calculator", "main.py", ["3 + 5"])
process_python_file("calculator", "tests.py")
process_python_file("calculator", "../main.py")
process_python_file("calculator", "nonexistent.py")
process_python_file("calculator", "lorem.txt")