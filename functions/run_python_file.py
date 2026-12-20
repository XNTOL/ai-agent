import os
import subprocess
schema_run_python_file = {
    "type":"function",
    "function": {
        "name":"run_python_file",
        "description":"Executes a Python file with optional arguments, returning its output",
        "parameters": {
            "type":"object",
            "properties": {
                "file_path": {
                    "type":"string",
                    "description":"File path to run the python file from."
                },
                "args": {
                    "type":"array",
                    "items": {
                        "type": "string",
                        "description":"An argument to pass to the script."

                    },
                    "description":"Any optional arguments to pass to the function."

                }
            },
        "required":["file_path"],
        },
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)
        result = subprocess.run(command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30)

        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output.append(f"STDERR: {result.stderr}")
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
