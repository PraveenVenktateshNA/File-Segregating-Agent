from pathlib import Path
from datetime import datetime

def scan_directory(root_folder):
    root = Path(root_folder)

    if not root.exists():
        print("Folder does not exist.")
        return
    
    for item in root.rglob("*"):
       if item.is_file():
        print('-' * 40)
        print(f"Name: {item.name}, Path: {item}")
        print(f"Extension: {item.suffix}")
        stats = item.stat()
        print(f"Size: {stats.st_size} bytes, Last Modified: {datetime.fromtimestamp(stats.st_mtime)}")
        print(f"Path: {item.resolve()}")
        print('-' * 40)
    
