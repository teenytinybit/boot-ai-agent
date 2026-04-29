import os
from google.genai import types

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    try:
        abs_wp = os.path.abspath(working_directory)
        abs_fp = os.path.normpath(os.path.join(abs_wp, file_path))
        is_valid_path = os.path.commonpath([abs_wp, abs_fp]) == abs_wp

        if not is_valid_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_fp):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        content = ""
        with open(abs_fp, "r") as f:
            content = f.read(10000)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {10000} characters]'

        return content
    except Exception as e:
        return f"Error: {e}"
