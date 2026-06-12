import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
        is_valid = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
        if not is_valid:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        is_directory = os.path.isdir(target_dir)
        if not is_directory:
            return f'Error: "{directory}" is not a directory'
        dir_contents = os.listdir(target_dir)
        result_string = ""
        for file_name in dir_contents:
            result_string += (f"- {file_name}: file_size={os.path.getsize(target_dir+"/"+file_name)} bytes, is_dir={os.path.isdir(target_dir+"/"+file_name)}\n")
        return result_string
    except Exception as err:
        return f"Error: could not establish working directory {err}"

