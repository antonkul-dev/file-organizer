from pathlib import Path
import logging
import argparse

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

#Create and configure Logger
logging.basicConfig(
    filename=Path(__file__).resolve().parent / "log.txt",
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

#Argument Parser
def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Organize files into categorized directories."
    )
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--execute", action="store_true", help="Actually move files")

    return parser.parse_args()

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
def organize_directory(directory: Path, dry_run : bool):
    dry = "[DRY RUN]"

    if not directory.exists():
        logger.error(f"Directory doesnt exists: {directory}")
        return
    if not directory.is_dir():
        logger.error(f"Given path is not a Directory: {directory}")
        return
    
    try:
        categorized_files = scan_directory(directory)
    except OSError as error:
        logger.error(f"Could not scan directory {directory}: {error}")
        return

    total_files = sum(len(files) for files in categorized_files.values())
    processed_files = 0
    print(f"PROGRESS: 0/{total_files}", flush=True)

    for category, files in categorized_files.items():
        new_folder = directory / category

        if dry_run:
            if not new_folder.exists():
                logger.info(f"{dry} Would create: {new_folder}")
            else:
                logger.debug(f"{dry} Directory already exists: {new_folder}")
        else:
            try:
                if not new_folder.exists():
                    new_folder.mkdir()
                    logger.info(f"Created Directory {new_folder}")
                else:
                    logger.debug(f"Directory already exists: {new_folder}")
            except OSError as error:
                logger.error(f"Could not make Directory {new_folder}: {error}")
                continue

        for file in files:
            destination = new_folder / file.name

            if dry_run:
                if not destination.exists():
                    logger.info(f"{dry} Would move: {file} to {destination}")
                else:
                    logger.warning(f"{dry}File already exists: {destination}")
            else:
                if not destination.exists():
                    try:
                        file.rename(destination)
                        logger.info(f"Moved: {file} to {destination}")
                    except OSError as error:
                        logger.error(f"Could not move {file.name}: {error}")
                else:
                    logger.warning(f"File already exists: {destination}")

            processed_files += 1
            print(f"PROGRESS: {processed_files}/{total_files}", flush=True)

def main():
    args = parse_arguments()
    
    directory = Path(args.directory)
    dry_run = not args.execute

    organize_directory(directory, dry_run)

if __name__ == "__main__":
    main()