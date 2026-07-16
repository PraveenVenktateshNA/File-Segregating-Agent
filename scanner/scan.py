from pathlib import Path
from datetime import datetime

extensions = {
    ".txt",
    ".pdf",
    ".docx",
}

def scan_directory(root_folder):
    root = Path(root_folder)

    if not root.exists():
        print("Folder does not exist.")
        return
    
    file = []
    
    for item in root.rglob("*"):
       if item.is_file() and item.suffix in extensions:
        file.append({
            "name": item.name,
            "path": str(item.resolve()),
            "extension": item.suffix.lower(),
            "size": item.stat().st_size
        })
        

    return file
    
