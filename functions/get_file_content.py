import os
from google.genai import types
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

        if not os.path.commonpath([working_directory_abs_path, target_file_path]) == working_directory_abs_path:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file_path):
                return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string

    except Exception as ex:
        return f'Error: {str(ex)}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the lesser of all content or the first 10000 characters of said content of a specified file path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to return content from, relative to the working directory (default is the working directory itself)",
            ),           
        },
        required=["file_path"],
    ),
)