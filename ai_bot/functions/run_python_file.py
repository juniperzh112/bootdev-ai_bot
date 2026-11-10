import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    d = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(d, file_path))
    valid_target_file = os.path.commonpath([d, target_file]) == d

    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    try:
        command = ["python3", target_file] + (args or [])
        
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=d,
        )
        if result.returncode != 0:
            return f'Error: Script "{file_path}" failed with code {result.returncode}: {result.stderr}'
        return f'Successfully ran "{file_path}": {result.stdout}'
    except Exception as e:
        return f'Error: {e}'