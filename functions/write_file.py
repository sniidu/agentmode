import os
from google.genai import types


def write_file(working_directory, file_path, content):
    abs_working_directory_path = os.path.abspath(working_directory)
    # Abspath in order to ret rid of traverses
    abs_file_path = os.path.abspath(os.path.join(abs_working_directory_path, file_path))
    if not abs_file_path.startswith(abs_working_directory_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        dir = os.path.dirname(abs_file_path)
        if not os.path.exists(dir):
            os.makedirs(dir)
        with open(abs_file_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: can't write contents to file {file_path} due to {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write provided content to provided file path. File path is relative to working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written",
            ),
        },
    ),
)
