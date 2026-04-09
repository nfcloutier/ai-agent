import os
import types
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

        if not os.path.commonpath([working_directory_abs_path, target_file_path]) == working_directory_abs_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as ex:
        return f'Error: {str(ex)}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content to the specified file path relative to the working directory returning a success string that includes the number of characters written",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the provided file path"
            ),
        },
        required=["file_path", "content"],
    ),
)