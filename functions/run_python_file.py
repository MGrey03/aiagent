
import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file in a specified directory relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Arguments to pass to the Python file",
                },
            },
            "required": ["file_path"]
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        if args:
            command.extend(args)

        output = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_dir_abs)

        output_str = ""
        if output.returncode != 0:
            output_str += f"Process exited with code {output.returncode}\n"
        if not output.stdout and not output.stderr:
            output_str += "No output produced\n"
        else:
            if output.stdout:
                output_str += f"STDOUT: {output.stdout}\n"
            if output.stderr:
                output_str += f"STDERR: {output.stderr}\n"

        return output_str


    except Exception as e:  
        return f"Error: executing Python file: {e}"
