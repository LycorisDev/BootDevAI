import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        files_info: list[str] = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"

# Old API
"""
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir = os.path.abspath(working_directory)
        
        target_dir = os.path.normpath(os.path.join(working_dir, directory))
        
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if not valid_target_dir:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if not os.path.isdir(target_dir):
            return (f'Error: "{directory}" is not a directory')
        # else:
            # print (f'Success: "{directory}" is within the working directory')
        
    except Exception as e:
        return f"Error: {e}"
    
    # return content string
    try:
        return_list = ["Result for current directory:"]
        for name in os.listdir(target_dir):
            full_path = os.path.join(target_dir, name)
            file_size = os.path.getsize(os.path.join(target_dir, name))
            is_dir = os.path.isdir(full_path)
            return_list.append(f"- {name}: file_size={file_size}, is_dir={is_dir}")
    except Exception as e:
        return (f"Error: {e}")
    
    return "\n".join(return_list)
    """