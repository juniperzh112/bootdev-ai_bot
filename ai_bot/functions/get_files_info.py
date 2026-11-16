import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        d = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(d, directory))
        
        if os.path.commonpath([d, target_dir]) != d:
            return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if not os.path.isdir(target_dir):
            return(f'Error: Directory "{directory}" is not a directory')

        results = [] 
        
        for file_name in os.listdir(target_dir):
            file_path = os.path.join(target_dir, file_name)
            file_data = {
                'name': file_name,
                'size': os.path.getsize(file_path),
                'is_directory': os.path.isdir(file_path)
            }
            results.append(f'- {file_data["name"]}: file_size={file_data["size"]}, is_dir={file_data["is_directory"]}')
        return '\n'.join(results)
    
    except Exception as e:
        return f'Error: {e}'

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