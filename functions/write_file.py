import os
schema_write_file = {
    "type":"function",
    "function": {
        "name":"write_file",
        "description":"Writes content to the given file.",
        "parameters": {
            "type":"object",
            "properties": {
                "file_path": {
                    "type":"string",
                    "description":"File path to write the content to, relative to working directory."
                },
                "content": {
                    "type":"string",
                    "description":"Includes content to write to the file."
                }
            },
        "required":["file_path","content"],
        },
    },
}
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, abs_file_path]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        check_parents = os.path.dirname(abs_file_path)
        os.makedirs(check_parents,exist_ok=True)
        with open(abs_file_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'"Error: Writing file {file_path}: {e}"'
