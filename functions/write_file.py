import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes a file (creating a directory structure if needed) in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text to be written to the file",
            )
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))
        is_valid = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory
        if not is_valid:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        is_dir = os.path.isdir(target_file)
        if is_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        needed_directories = os.path.dirname(target_file)
        os.makedirs(needed_directories, exist_ok=True)

        f = open(target_file, mode='w')
        f.write(content)
        f.close()
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as err:
        return(f"Error: file write error - {err}")