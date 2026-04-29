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


def get_files_info(working_directory, directory="."):
    try:
        abpath = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(abpath, directory))
        is_valid_path = os.path.commonpath([abpath, full_path]) == abpath
        if not is_valid_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        file_data_items = []
        for item in os.listdir(full_path):
            item_fullpath = os.path.normpath(os.path.join(full_path, item))
            data = f"- {item}: file_size={os.path.getsize(item_fullpath)} bytes, is_dir={os.path.isdir(item_fullpath)}"
            file_data_items.append(data)
    except Exception as e:
        return f"Error: {e}"

    return "\n".join(file_data_items)
