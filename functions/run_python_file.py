import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the script, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Specific function arguments (defaults to None is arguments aer not required)",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        wd_abs = os.path.abspath(working_directory)
        fp_abs = os.path.normpath(os.path.join(wd_abs, file_path))
        is_valid_fp = os.path.commonpath([wd_abs, fp_abs]) == wd_abs

        if not is_valid_fp:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(fp_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", fp_abs]
        if args is not None:
            command.extend(args)

        cp: subprocess.CompletedProcess = subprocess.run(
            command,
            text=True,
            timeout=30000,
            capture_output=True,
        )
        out_s = ""
        if cp.returncode != 0:
            out_s += f"Process exited with code {cp.returncode}\n"

        if cp.stderr is None and cp.stdout is None:
            out_s += "No output produced\n"
        if cp.stderr is not None and cp.stderr.strip() != "":
            out_s += f"STDERR: {cp.stderr}\n"
        if cp.stdout is not None and cp.stdout.strip() != "":
            out_s += f"STDOUT: {cp.stdout}\n"

        return out_s
    except Exception as e:
        return f"Error: executing Python file: {e}"
