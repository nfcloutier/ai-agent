import os
def get_files_info(working_directory, directory="."):
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory_abs_path, directory))

        if not os.path.commonpath([working_directory_abs_path, target_directory]) == working_directory_abs_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'
        
        for item in os.listdir(target_directory):
            filepath = os.path.join(target_directory, item)
            print(f"- {item}: file_size={os.path.getsize(filepath)} bytes, is_dir={os.path.isdir(filepath)}")
    except Exception as ex:
        return f'Error: {str(ex)}'