from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_files_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_to_file, write_file

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_files_content,
        schema_run_python_file,
        schema_write_to_file,
    ],
)

function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(fn_call: types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {fn_call.name}({fn_call.args})")
    else:
        print(f" - Calling function: {fn_call.name}")

    fname = fn_call.name or ""
    if fname not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=fname,
                    response={"error": f"Unknown function: {fname}"},
                )
            ],
        )

    args = dict(fn_call.args) if fn_call.args else {}
    args["working_directory"] = "./calculator"

    res = function_map[fname](**args)

    return types.Content(
        role="tool",
        parts=[types.Part.from_function_response(name=fname, response={"result": res})],
    )
