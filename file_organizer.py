from pathlib import Path
FILE_CATEGORIES = {
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".odt", ".xlsx", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".aac"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css"},
    "Applications": {".exe", ".msi", ".deb", ".rpm", ".appimage"}
}

def categorize_file(filename: str) -> str:
    extension = Path(filename).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

def scan_directory(directory: Path) -> dict:
    directoryDict = {
        "Documents": {},
        "Images": {},
        "Videos": {},
        "Audio": {},
        "Archives": {},
        "Code": {},
        "Applications": {},
        "Other": {},
    }
    
    for file in directory.iterdir():
        if file.is_file():
            print(file.name, categorize_file(file.name))
    return