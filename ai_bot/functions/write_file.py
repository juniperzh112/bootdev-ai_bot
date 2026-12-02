import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    
    d = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(d, file_path))
    valid_target_file = os.path.commonpath([d, target_file]) == d
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
            
    if not valid_target_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
            
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        with open(target_file, "w") as f:
            f.write(content)
    except Exception as e:
        return(f'Error: {e}')

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory"
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file"
                }
            },
            "required": ["file_path", "content"]
        }
    }
}