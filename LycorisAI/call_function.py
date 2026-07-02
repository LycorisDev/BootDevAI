import json
from collections.abc import Callable
from functions.get_files_info import *
from functions.get_file_content import *
from functions.over_write_files import *
from functions.run_python_file import *

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_write_file,
    schema_write_file
]

function_map: dict[str, Callable[..., str]] = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name not in function_map:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }
        
    WORKING_DIR = "./calculator"

    function_args["working_directory"] = WORKING_DIR
    result = function_map[function_name](**function_args)

    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
    }

# Old API
"""# Functioncall has a name and dict of args vvv
def call_function(function_call: types.FunctionCall, verbose: bool = False) -> types.Content:
    function_name = function_call.name or ""
    
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
        
    if not function_name or function_name not in function_map:
        return types.Content( role="tool", parts=[
        types.Part.from_function_response(
            name=function_name,
            response={"error": f"Unknown function: {function_name}"},
            )   
        ],
    )

    args = dict(function_call.args) if function_call.args else {}
    
    args["working_directory"] = "./calculator"
    
    # returns string
    function_result = function_map[function_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )"""
