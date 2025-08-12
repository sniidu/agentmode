import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_directory_path = os.path.abspath(working_directory)
    if directory not in os.listdir(abs_working_directory_path) and directory != ".":
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    files_path = os.path.join(abs_working_directory_path, directory)

    if not os.path.isdir(files_path):
        return f'Error: "{directory}" is not a directory'

    result = []

    for file in os.listdir(files_path):
        try:
            file_path = os.path.join(files_path, file)
            specs = f"- {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}"
            result.append(specs)
        except Exception as e:
            return f"Error: can't parse information for file {file} due to {e}"
    return result


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
