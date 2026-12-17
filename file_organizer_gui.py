import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
from pathlib import Path


def browse_directory(entry):
    directory = filedialog.askdirectory()

    if directory:
        entry.delete(0, tk.END)
        entry.insert(0, directory)

def directory_not_selected():
    messagebox.showwarning(
        "Missing directory",
        "Please select a directory first."
    )
    
def check_process(root, process):
    if process.poll() is None:
        root.after(100, lambda: check_process(root, process))
    else:
        root.destroy()

def run_organizer(root, directory_entry, dry_run, open_log,
                  run_button, cancel_button, dry_run_checkbox,
                  open_log_checkbox):
    directory = directory_entry.get()
    if not directory:
        directory_not_selected()
        return

    dry = dry_run.get()
    log = open_log.get()

    script_dir = Path(__file__).resolve().parent
    command = [str(script_dir / "organize"), "--run", directory]

    if not dry:
        command.append("--execute")

    if log:
        command.append("--log")

    try:
        process = subprocess.Popen(command)
    except OSError as error:
        print(f"Could not start organizer: {error}")
        return
    
    run_button.config(state="disabled")
    cancel_button.config(state="disabled")
    directory_entry.config(state="disabled")
    dry_run_checkbox.config(state="disabled")
    open_log_checkbox.config(state="disabled")
    check_process(root, process)

def main():
    root = tk.Tk()

    # Window configuration
    root.title("File Organizer")
    root.geometry("600x400")
    root.resizable(False, False)

    #Directory Frame
    directory_frame = ttk.Frame(root)
    directory_frame.grid(row=0, column=0, padx=10, pady=10, sticky="w")

    label = ttk.Label(directory_frame, text="Directory:")
    label.pack(side="left", padx=(0, 10))

    directory_entry = ttk.Entry(directory_frame, width=30)
    directory_entry.pack(side="left", padx=(0, 5))

    browse_button = ttk.Button(
        directory_frame,
        text="Browse",
        command=lambda: browse_directory(directory_entry)
    )
    browse_button.pack(side="left")

    # Dry Run checkbox
    dry_run = tk.BooleanVar(value=False)

    dry_run_checkbox = ttk.Checkbutton(
        root,
        text="Dry Run",
        variable=dry_run
    )
    dry_run_checkbox.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    # Open log checkbox
    open_log = tk.BooleanVar(value=False)

    open_log_checkbox = ttk.Checkbutton(
        root,
        text="Open log after execution",
        variable=open_log
    )
    open_log_checkbox.grid(row=2, column=0, padx=10, pady=10, sticky="w")

    # Action buttons
    button_frame = ttk.Frame(root)
    button_frame.grid(row=3, column=0, columnspan=3, pady=(160, 20))

    run_button = ttk.Button(
        button_frame,
        text="Run",
        command=lambda: run_organizer(
                            root, directory_entry, dry_run, open_log,
                            run_button, cancel_button, dry_run_checkbox,
                            open_log_checkbox
                        )
    )
    run_button.pack(side="left", padx=10)

    cancel_button = ttk.Button(
        button_frame,
        text="Cancel",
        command=root.destroy
    )
    cancel_button.pack(side="left", padx=10)

    root.mainloop()


if __name__ == "__main__":
    main()