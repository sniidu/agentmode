import os
from google.genai import types
import subprocess


def run_python_file(working_directory, file_path):
    abs_working_directory_path = os.path.abspath(working_directory)
    # Abspath in order to ret rid of traverses
    abs_file_path = os.path.abspath(os.path.join(abs_working_directory_path, file_path))
    if not abs_file_path.startswith(abs_working_directory_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path) or not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if os.path.splitext(abs_file_path)[1] != ".py":
        return f'Error: "{file_path}" is not a Python file.'

    try:
        process = subprocess.run(
            ["uv", "run", abs_file_path],
            cwd=abs_working_directory_path,
            capture_output=True,
            text=True,
            timeout=30,
        )
        if process.returncode != 0:
            exitcode = f"Process exited with code {process.returncode}"
        else:
            exitcode = ""
        return f"STDOUT: {process.stdout} STDERROR: {process.stderr} {exitcode}"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file from provided filepath. Filepath is relative to working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of executable, relative to the working directory",
            ),
        },
    ),
)
