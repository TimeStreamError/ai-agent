import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="An optional list of arguments in string format to pass to the python program being run"
            )
        },
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))
        is_valid = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory
        if not is_valid:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(target_file)
        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        subprocess_result = subprocess.run(command, text=True, timeout=30, capture_output=True)
        result = ""
        if subprocess_result.returncode != 0:
            result = f"Process exited with code {subprocess_result.returncode}\n"
        if (subprocess_result.stdout == None) and (subprocess_result.stderr == None):
            result += "No output produced"
            return result
        
        if (subprocess_result.stdout == None):
            result += f"STDERR: {subprocess_result.stderr}"
            return result
        if (subprocess_result.stderr == None):
            result += f"STDOUT: {subprocess_result.stdout}"
            return result
        
        result += f"STDOUT: {subprocess_result.stdout}\nSTDERR: {subprocess_result.stderr}"
        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"