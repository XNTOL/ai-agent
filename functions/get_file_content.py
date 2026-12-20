import os
schema_get_file_content = {
    "type":"function",
    "function": {
        "name":"get_file_content",
        "description":"Lists file content upward to the maximum character limit.",
        "parameters": {
            "type":"object",
            "properties": {
                "file_path": {
                    "type":"string",
                    "description":"File path to read the content from, relative to working directory."
                },
            },
        "required":["file_path"],
        },
    },
}
from config import MAX_CHARS
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += (f'[...File "{file_path}" truncated at {MAX_CHARS} characters]')
        return content
    except Exception as e:
        return f'"Error: reading file {file_path}": {e}'
