# File Organizer

A simple file organizer written in Python with a Bash interface and a Tkinter GUI.

The program scans a directory and organizes files into categories based on their file extensions.

## Features

- Automatic file organization
- Command-line interface
- Tkinter graphical interface
- Dry Run mode
- Logging
- Progress reporting
- Basic file collision handling

## Requirements

- Python 3
- Bash
- Tkinter

## Usage

Clone the repository and navigate into the project directory.

### Graphical Interface

Start the GUI:

```bash
./organize
```

Select a directory and choose whether to use Dry Run mode or open the log after execution.

### Command Line

Run the organizer in Dry Run mode:

```bash
./organize --run /path/to/directory
```

Execute the actual file operations:

```bash
./organize --run /path/to/directory --execute
```

Open the log automatically after execution:

```bash
./organize --run /path/to/directory --execute --log
```

### Dry Run

Dry Run simulates the organization process without moving any files.

This allows you to preview the planned changes before executing them.

## Testing

The repository includes two scripts for generating and cleaning test files.

Generate test files:

```bash
bash scripts/generate_test_files.sh
```

Remove test files:

```bash
bash scripts/clean_tests.sh
```

Use these scripts to test the organizer without risking your personal files.

## Project Structure

```text
file-organizer/
├── file_organizer.py
├── file_organizer_gui.py
├── organize
├── scripts/
│   ├── generate_test_files.sh
│   └── clean_tests.sh
└── README.md
```

## License

This project is open-source.