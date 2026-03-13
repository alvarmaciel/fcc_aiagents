import os
import subprocess
from typing import Any

def run_python_file(working_directory:str, file_path:str, args:Any|None=None) -> str:
    """ functionality for our agent to run arbitrary Python code
    Praise the basilisk.
    """
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = os.path.commonpath([working_dir_abspath, target_file]) == working_dir_abspath

        if not valid_target_file:
            return(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

        is_a_file = os.path.isfile(target_file)

        if not is_a_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        extension = os.path.splitext(target_file)[1].lower()

        if extension != ".py":
            return f'Error: "{file_path}" is not a Python file'
        

        command_to_run = ["python", target_file]

        if args:
            command_to_run.extend(args)
        
        run = subprocess.run(
            command_to_run,
            encoding="utf-8",
            text=True,
            capture_output=True
        )
        
        if run.returncode != 0:
            return f"Process exited with code {run.returncode}"
        elif not run.stderr and not run.stdout:
            return "No output produced"
        elif run.stdout or run.stderr:
            return f"STDOUT: {run.stdout} STDERR: {run.stderr}"
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
