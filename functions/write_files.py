import os

def write_file(working_directory:str, file_path:str, content:str)-> str:
    """Function to  write and overwrite files
    Args:
       working_directory: String. Directory root harcoded by us for the LLM.
                           As a way of control the scope of action the Agent
        file_path: String. file path to write int
    Return:
        String if fails or succed
    """
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = os.path.commonpath([working_dir_abspath, target_file]) == working_dir_abspath

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        is_a_dir = os.path.isdir(target_file)

        if is_a_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        directories_to_create = os.path.split(target_file)[0]

        os.makedirs(directories_to_create, mode=0o655, exist_ok=True)
        
        
        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f'Error: {e!s}'

