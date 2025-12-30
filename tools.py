from pathlib import Path

base_dir = Path("./")

def read_file(name: str) -> str:
    '''
    read the content from the file. If file doesn't exist, return an error
    
    Args:
        name (str): file name to read

    Returns:
        str: content of file, or error 
    '''
    path = Path(base_dir, name)
    print(f"reading file {path}")
    try:
        with open(path, 'r') as f:
            content = f.read()
            return content
    except Exception as e:
        return f"Error occured: {e}"

def list_file() -> list[str]:
    '''
    List all the files in the base directory
    
    Returns:
        list[str]: list of file names
    '''
    files = [p.name for p in base_dir.iterdir() if p.is_file()]

    return files

def rename_file(name: str, new_name: str) -> str:
    '''
    rename the file name with new_name
    
    Args:
        name (str): the name of original file
        new_name (str): the new name for the file

    Returns:
        str: indication of whether the rename is success or not
    '''
    try:
        path = Path(base_dir, name)
        renamed_path = Path(base_dir, new_name)
        path.rename(renamed_path)
        return f"file {name} is renamed to {new_name}"

    except Exception as e:
        return f"Error occurred: {e}"



if __name__ == "__main__":
    a = list_file()
    print(a)
    b = read_file(".gitignore")
    print(b)
    rename_file("test.txt", "success.txt")
    rename_file("success.txt", "test.txt")

    