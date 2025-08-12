import os
from google.genai import types

MAXCHARS = 10000


def get_file_content(working_directory, file_path):
    abs_working_directory_path = os.path.abspath(working_directory)
    # Abspath in order to ret rid of traverses
    abs_file_path = os.path.abspath(os.path.join(abs_working_directory_path, file_path))
    if not abs_file_path.startswith(abs_working_directory_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    # If either doesn't exist or is not file
    if not os.path.exists(abs_file_path) or not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(abs_file_path, "r") as f:
            file_content = f.read(MAXCHARS)
            if len(file_content) == MAXCHARS:
                return (
                    file_content
                    + f'[...File "{file_path}" truncated at 10000 characters]'
                )
            else:
                return file_content
    except Exception as e:
        return f"Error: can't return contents of file {file_path} due to {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Print contents of provided file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read from, relative to the working directory",
            ),
        },
    ),
)
