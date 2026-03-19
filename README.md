# File Organizer (Folder Cleanup Automation)

## Description
This Python automation script is designed to organize cluttered directories. It scans a user-specified path and automatically categorizes files into designated subfolders based on their file extensions (e.g., images, documents, executables, databases).

## Core Logic and Architecture

1. **Ruleset Dictionary:** A base configuration dictionary is defined where the keys represent the target destination categories (e.g., "documents") and the values are lists of associated file extensions (e.g., `[".pdf", ".docx"]`).

2. **Time Complexity Optimization (Reverse Mapping):** To avoid inefficient $O(n)$ nested loops when processing large amounts of files, the script pre-processes the `ruleset` during the initialization phase. It creates a "reverse map" (`mapping_ext`) establishing a one-to-one relationship (extension -> category). This allows the main execution loop to validate each file in constant $O(1)$ time using hash table lookups.

3. **Safe Path Handling:** It utilizes Python's native `os` library (`os.path.join`, `os.path.splitext`) to build dynamic absolute paths. This ensures the script is strictly cross-platform and prevents errors caused by manual string concatenation.

4. **Fail-Safe Directory Creation:** Implements `os.makedirs(new_path, exist_ok=True)` to generate destination folders dynamically without halting execution if the directory already exists, effectively preventing race conditions.

## Prerequisites
- Python 3.x installed.
- Required modules (Python native, no external installation needed): `os`, `shutil`, `time`.

## Usage

1. Run the script in your terminal: `python script_name.py`
2. When prompted, input the absolute path of the folder you wish to organize (e.g., `C:\Users\Username\Downloads`).
3. The script will list all detected files within the directory.
4. Confirm the execution by typing `Y` (Yes) or `N` (No).
5. The script will iterate through the files and use `shutil.move` to relocate them, printing a log of each movement to the console.



-- might do ux
