import os
from google.genai import types

schema_write_to_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        abspath = os.path.abspath(working_directory)
        abs_fp = os.path.normpath(os.path.join(abspath, file_path))
        is_valid_fp = os.path.commonpath([abspath, abs_fp]) == abspath

        if not is_valid_fp:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(abs_fp):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        os.makedirs(abspath, exist_ok=True)

        with open(abs_fp, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
