from functions.write_file import write_file

def process_write_file(dir: str, file:str, content: str) -> None:
    results = write_file(dir, file, content)
    print(results)

process_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
process_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
process_write_file("calculator", "/tmp/temp.txt", "this should not be allowed")