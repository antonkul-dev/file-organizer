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
    "Applications": {".exe", ".msi", ".deb", ".rpm", ".appimage"},
    "Other": set()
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
    categorized_files = {category: [] for category in FILE_CATEGORIES}

    for file in directory.iterdir():
        if file.is_file():
            categorized_files[categorize_file(file.name)].append(file)

    return categorized_files

#Organizes the Directory
def organize_directory(directory: Path, dry_run : bool = True):
    categorized_files = scan_directory(directory)
    dry = "[DRY RUN]"

    for category, files in categorized_files.items():
        new_folder = directory / category

        if dry_run:
            if not new_folder.exists():
                print(f"{dry} Create Directory {new_folder}")
            else:
                print(f"{dry} Directory already exists: {new_folder}")
        else:
            try:
                new_folder.mkdir(exist_ok=True)
            except OSError as error:
                print(f"Could not make Directory {new_folder}: {error}")
                continue

        for file in files:
            destination = new_folder / file.name

            if dry_run:
                if not destination.exists():
                    print(f"{dry} Move {file} to {destination}")
                else:
                    print(f"{dry}{destination} already exists!")
            else:
                if not destination.exists():
                    try:
                        file.rename(destination)
                    except OSError as error:
                        print(f"Could not move {file.name}: {error}")
                else:
                    print(destination, "already exists!")