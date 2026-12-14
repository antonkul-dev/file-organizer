from pathlib import Path

#Dictionary of extensions
#Extensions can be moved or added freely from Category to Category
FILE_CATEGORIES = {
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".odt", ".xlsx", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".aac"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css"},
    "Applications": {".exe", ".msi", ".deb", ".rpm", ".appimage"}
}

#Catedorize the Files by their extensions
def categorize_file(filename: str) -> str:
    extension = Path(filename).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

#Gives back a Categorization of all Files on a given Path
def scan_directory(directory: Path) -> dict:
    categorized_files = {
        "Documents": [],
        "Images": [],
        "Videos": [],
        "Audio": [],
        "Archives": [],
        "Code": [],
        "Applications": [],
        "Other": [],
    }

    for file in directory.iterdir():
        if file.is_file():
            categorized_files[categorize_file(file.name)].append(file)
    return categorized_files

def organize_directory(directory: Path):
    categorized_files = scan_directory(directory)
    for category, files in categorized_files.items():
        new_folder = directory / category
        new_folder.mkdir(exist_ok=True)
        for file in files:
            destination = new_folder / file.name
            if not destination.exists():
                file.rename(destination)
            else:
                print(destination, "already exists!")