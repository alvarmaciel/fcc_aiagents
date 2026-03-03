import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    """function that can get the contents of a directory

    Args:
       working_directory: String. Directory root harcoded by us for the LLM.
                           As a way of control the scope of action the Agent
        dfile_path: String. file path to get
    Return:
        content: String. Content ofo the file
    """
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = os.path.commonpath([working_dir_abspath, target_file]) == working_dir_abspath

        if not valid_target_file:
            return(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

        is_a_file = os.path.isfile(target_file)

        if not is_a_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f'Error: {e!s}'
