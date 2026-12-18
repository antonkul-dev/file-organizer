import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
from pathlib import Path
import threading
import queue


def enable_controls(run_button, cancel_button, browse_button,
                    directory_entry, dry_run_checkbox, open_log_checkbox):
    run_button.config(state="normal")
    cancel_button.config(state="disabled")
    browse_button.config(state="normal")
    directory_entry.config(state="normal")
    dry_run_checkbox.config(state="normal")
    open_log_checkbox.config(state="normal")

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

def cancel_process(current_process):
    process = current_process["process"]

    if process is not None and process.poll() is None:
        current_process["cancelled"] = True
        process.terminate()

def finish_process(root, loading_window, current_process,
                   run_button, cancel_button, browse_button,
                   directory_entry, dry_run_checkbox, open_log_checkbox):

    loading_window.destroy()

    enable_controls(
        run_button, cancel_button, browse_button,
        directory_entry, dry_run_checkbox, open_log_checkbox
    )   

    current_process["process"] = None
    current_process["loading_window"] = None

def check_process(root, process, output_queue, reader_state,
                  current_process, loading_window, progress, label,
                  run_button, cancel_button, browse_button,
                  directory_entry, dry_run_checkbox, open_log_checkbox):

    while True:
        try:
            line = output_queue.get_nowait()
        except queue.Empty:
            break

        if line is None:
            reader_state["finished"] = True
            continue

        if line.startswith("PROGRESS:"):
            current, total = map(
                int,
                line.replace("PROGRESS:", "").strip().split("/")
            )

            if total > 0:
                percentage = current / total * 100
                progress.config(value=percentage)
                label.config(text=f"Organizing files... {percentage:.0f}%")

    process_finished = process.poll() is not None
    reader_finished = reader_state["finished"]

    if not (process_finished and reader_finished):
        root.after(
            100,
            lambda: check_process(
                root, process, output_queue, reader_state,
                current_process, loading_window, progress, label,
                run_button, cancel_button, browse_button,
                directory_entry, dry_run_checkbox, open_log_checkbox
            )
        )
        return

    if current_process["cancelled"]:
        label.config(text="Cancelled!")
    elif process.returncode == 0:
        progress.config(value=100)
        label.config(text="Completed!")
    else:
        label.config(text="An error occurred!")

    root.after(
        1500,
        lambda: finish_process(
            root, loading_window, current_process,
            run_button, cancel_button, browse_button,
            directory_entry, dry_run_checkbox, open_log_checkbox
        )
    )

def show_loading_window(root):
    loading_window = tk.Toplevel(root)
    loading_window.title("Working...")
    loading_window.geometry("350x120")
    loading_window.resizable(False, False)

    label = ttk.Label(loading_window, text="Organizing files...")
    label.pack(pady=(20, 10))

    progress = ttk.Progressbar(
        loading_window,
        mode="determinate",
        maximum=100,
        length=300
    )
    progress.pack(pady=5)

    return loading_window, progress, label

def read_process_output(process, output_queue):
    try:
        for line in process.stdout:
            output_queue.put(line.strip())
    finally:
        process.stdout.close()
        output_queue.put(None)

def run_organizer(root, directory_entry, dry_run, open_log,
                  run_button, cancel_button, browse_button,
                  dry_run_checkbox, open_log_checkbox, current_process):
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
        process = subprocess.Popen(
                            command,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT,
                            text=True,
                            bufsize=1
                            )
    except OSError as error:
        print(f"Could not start organizer: {error}")
        return
    
    current_process["process"] = process
    current_process["cancelled"] = False
    
    run_button.config(state="disabled")
    cancel_button.config(state="normal")
    directory_entry.config(state="disabled")
    dry_run_checkbox.config(state="disabled")
    open_log_checkbox.config(state="disabled")
    browse_button.config(state="disabled")

    loading_window, progress, label = show_loading_window(root)
    current_process["loading_window"] = loading_window

    output_queue = queue.Queue()
    reader_state = {"finished": False}

    reader = threading.Thread(
        target=read_process_output,
        args=(process, output_queue),
        daemon=True
    )
    reader.start()

    check_process(
        root, process, output_queue, reader_state,
        current_process, loading_window, progress, label,
        run_button, cancel_button, browse_button,
        directory_entry, dry_run_checkbox, open_log_checkbox
    )

def main():
    root = tk.Tk()
    current_process = {
        "process": None,
        "loading_window": None,
        "cancelled": False
    }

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
    open_log = tk.BooleanVar(value=True)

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
            run_button, cancel_button, browse_button,
            dry_run_checkbox, open_log_checkbox, current_process
            )
        )
    run_button.pack(side="left", padx=10)

    cancel_button = ttk.Button(
        button_frame,
        text="Cancel",
        command=lambda: cancel_process(current_process)
    )
    cancel_button.pack(side="left", padx=10)

    root.mainloop()


if __name__ == "__main__":
    main()