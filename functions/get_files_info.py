import os
from os.path import isdir

from google.genai.types import CachedContent


def get_files_info(working_directory:str, directory:str="") -> str:
    """List content of a directory and print files and directry metadata

    Args:
        working_directory: String. Directory root harcoded by us for the LLM.
                           As a way of control the scope of action the Agent
        directory: String. It threated as a relative path within working_directory
    Return:
        directory_metadata: String. Files and directory metadata
    """
    try:
        directory_metadata = ""
        working_dir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, directory))
        if not os.path.isdir(target_dir):
            print(f'Error: "{directory}" is not a directory')

        # Check if working dir and dir falls within
        valid_target_dir = os.path.commonpath([working_dir_abspath, target_dir]) == working_dir_abspath

        if not valid_target_dir:
            return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

        content= os.listdir(target_dir)

        for item in content:
            item_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            directory_metadata += f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"

        return directory_metadata
    except Exception as e:
        return f"Error: {e}"
