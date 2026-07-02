import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        with open(abs_file_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: writing to file: {e}"


#Old API
"""schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file at the given path within the working directory. Creates any missing parent directories as needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required = ["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path of the target file within the working directory (e.g., 'main.py' or 'pkg/calculator.py'). Combined with the working directory to form the full file path.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description = "A string representing the content with which the existing content will be replaced.",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir = os.path.abspath(working_directory)
        
        target_file = os.path.normpath(os.path.join(working_dir, file_path))
        
        valid_file_path = os.path.commonpath([working_dir, target_file]) == working_dir

        if not valid_file_path:
            return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        
        if os.path.isdir(target_file):
            return (f'Error: Cannot write to "{file_path}" as it is a directory')
        
        full_path = os.makedirs(os.path.dirname(target_file), exist_ok=True)
        
        with open(target_file, "w") as f:
            f.write(content)
            
        return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
        
    except Exception as e:
        return (f"Error: {e}")"""
