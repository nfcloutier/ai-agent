import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

        if not os.path.commonpath([working_directory_abs_path, target_file_path]) == working_directory_abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        
        if not args is None:
            command.extend(args)
        
        outputString = ""

        result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            outputString += f"Process exited with code {result.returncode}\n"
        
        if result.stdout is None and result.stderr is None:
            outputString += "No output produced"
        else:
            outputString += f"STDOUT: {result.stdout}"
            outputString += f"STDERR: {result.stderr}\n"        
        
        return outputString

    except Exception as ex:
        return f"Error: executing Python file: {ex}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file at the provided file path relative to the working directory, via a python interpreter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(                
                type=types.Type.STRING,
                description="The python file path to be run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments to be supplied to the python file for context when it is run via the interpreter",
                items=types.Schema(
                    type=types.Type.STRING
                ),
            ),
        },
        required=["file_path"],
    ),
)