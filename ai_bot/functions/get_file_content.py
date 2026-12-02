import os
from config import MAX_FILE_SIZE

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        d = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(d, file_path))
        valid_target_file = os.path.commonpath([d, target_file]) == d
        
        if not valid_target_file:
            return(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.isfile(target_file):
            return(f'Error: File "{file_path}" is not a file')

        with open(target_file) as f:
            file_content = f.read(MAX_FILE_SIZE)
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_FILE_SIZE} characters]'
        return file_content

        
    except Exception as e:
        return f'Error: {e}'


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Retrieves the content of a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory"
                }
            },
            "required": ["file_path"]
        }
    }
}
