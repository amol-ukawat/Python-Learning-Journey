import os

def list_directory_contents(path='.'):
    """Return list of all entries (files + directories) in the given directory."""
    try:
        return os.listdir(path)
    except (FileNotFoundError, NotADirectoryError):
        print(f"Error: Path does not exist or is not a directory: {path}")
    except PermissionError:
        print(f"Error: Permission denied to access: {path}")
    except OSError as e: 
        print(f"OS error: {e}")
    return []

def list_only_files(path='.'):
    """Return list of filenames only (excluding directories)."""
    entries = list_directory_contents(path)
    return [name for name in entries
            if os.path.isfile(os.path.join(path, name))]

if __name__ == '__main__':
    dir_path = input("Enter directory path (leave blank for current): ").strip() or '.'
    print(f"\nContents of directory '{dir_path}':")
    for name in list_directory_contents(dir_path):
        full = os.path.join(dir_path, name)
        label = "[D]" if os.path.isdir(full) else "[F]"
        print(f"  {label} {name}")
    
    print("\:")
    for fname in list_only_files(dir_path):
        print(f"  {fname}")