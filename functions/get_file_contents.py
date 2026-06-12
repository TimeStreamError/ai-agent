import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_contents = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the contents of a file in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File to retrieve contents from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory: str, file_path: str = ".") -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))
        is_valid = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory
        if not is_valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(target_file)
        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        f = open(target_file)
        content = f.read(MAX_CHARS)
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content

    except Exception as err:
        return f"Error: something evil messed up [{err}]"