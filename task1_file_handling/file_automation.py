"""
Task 1: Python File Handling & Automation
Alfido Tech - Python Developer Internship

What this script does:
1. Creates a sample folder structure with a few text files
2. Reads and writes to .txt and .csv files
3. Automates file operations: rename, move, delete
4. Uses try-except everywhere so the script never crashes on a missing
   file / folder / permission issue - it just prints a clear error message

Run it with:  python file_automation.py
"""

import os
import csv
import shutil


# ------------------------------------------------------------------
# SETUP: folders used by this script
# ------------------------------------------------------------------
BASE_DIR = "workspace"                 # where we create/read/write files
ARCHIVE_DIR = os.path.join(BASE_DIR, "archive")   # where renamed/moved files go


def setup_folders():
    """Create the base and archive folders if they don't already exist."""
    try:
        os.makedirs(BASE_DIR, exist_ok=True)
        os.makedirs(ARCHIVE_DIR, exist_ok=True)
        print(f"[OK] Folders ready: '{BASE_DIR}/' and '{ARCHIVE_DIR}/'")
    except OSError as e:
        # OSError covers permission errors, invalid paths, etc.
        print(f"[ERROR] Could not create folders: {e}")


# ------------------------------------------------------------------
# 1. WRITE & READ a .txt FILE
# ------------------------------------------------------------------
def write_text_file(filename, lines):
    """Write a list of strings to a text file, one per line."""
    path = os.path.join(BASE_DIR, filename)
    try:
        with open(path, "w") as f:        # "with" auto-closes the file
            for line in lines:
                f.write(line + "\n")
        print(f"[OK] Wrote {len(lines)} lines to {path}")
    except IOError as e:
        print(f"[ERROR] Could not write to {path}: {e}")


def read_text_file(filename):
    """Read and print a text file's contents line by line."""
    path = os.path.join(BASE_DIR, filename)
    try:
        with open(path, "r") as f:
            print(f"\n--- Contents of {path} ---")
            for line_number, line in enumerate(f, start=1):
                print(f"{line_number}: {line.strip()}")
    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
    except IOError as e:
        print(f"[ERROR] Could not read {path}: {e}")


# ------------------------------------------------------------------
# 2. WRITE & READ a .csv FILE
# ------------------------------------------------------------------
def write_csv_file(filename, header, rows):
    """Write tabular data (header + rows) to a CSV file."""
    path = os.path.join(BASE_DIR, filename)
    try:
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)
        print(f"[OK] Wrote {len(rows)} rows to {path}")
    except IOError as e:
        print(f"[ERROR] Could not write CSV {path}: {e}")


def read_csv_file(filename):
    """Read a CSV file and print it as a simple table."""
    path = os.path.join(BASE_DIR, filename)
    try:
        with open(path, "r", newline="") as f:
            reader = csv.reader(f)
            print(f"\n--- Contents of {path} ---")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
    except csv.Error as e:
        print(f"[ERROR] Could not parse CSV {path}: {e}")


# ------------------------------------------------------------------
# 3. AUTOMATE FILE OPERATIONS: rename, move, delete
# ------------------------------------------------------------------
def rename_file(old_name, new_name):
    """Rename a file inside BASE_DIR."""
    old_path = os.path.join(BASE_DIR, old_name)
    new_path = os.path.join(BASE_DIR, new_name)
    try:
        os.rename(old_path, new_path)
        print(f"[OK] Renamed '{old_name}' -> '{new_name}'")
    except FileNotFoundError:
        print(f"[ERROR] Cannot rename - file not found: {old_path}")
    except FileExistsError:
        print(f"[ERROR] Cannot rename - '{new_name}' already exists")
    except OSError as e:
        print(f"[ERROR] Rename failed: {e}")


def move_file(filename, destination_folder=ARCHIVE_DIR):
    """Move a file from BASE_DIR into another folder (e.g. archive)."""
    source_path = os.path.join(BASE_DIR, filename)
    try:
        shutil.move(source_path, destination_folder)
        print(f"[OK] Moved '{filename}' -> '{destination_folder}/'")
    except FileNotFoundError:
        print(f"[ERROR] Cannot move - file not found: {source_path}")
    except shutil.Error as e:
        print(f"[ERROR] Move failed: {e}")


def delete_file(filename, in_folder=BASE_DIR):
    """Delete a file. Wrapped in try-except so a missing file won't crash us."""
    path = os.path.join(in_folder, filename)
    try:
        os.remove(path)
        print(f"[OK] Deleted '{path}'")
    except FileNotFoundError:
        print(f"[ERROR] Cannot delete - file not found: {path}")
    except PermissionError:
        print(f"[ERROR] Cannot delete - permission denied: {path}")


# ------------------------------------------------------------------
# MAIN: demo run showing every feature in action
# ------------------------------------------------------------------
def main():
    setup_folders()

    # --- TXT demo ---
    write_text_file("notes.txt", ["Learning Python", "File handling task", "Alfido Tech internship"])
    read_text_file("notes.txt")

    # --- CSV demo ---
    header = ["Name", "Task", "Status"]
    rows = [
        ["Karthik", "File Handling", "In Progress"],
        ["Karthik", "API Integration", "Pending"],
        ["Karthik", "Pandas Analysis", "Pending"],
    ]
    write_csv_file("tasks.csv", header, rows)
    read_csv_file("tasks.csv")

    # --- Automation demo: rename -> move -> delete ---
    rename_file("notes.txt", "notes_final.txt")
    move_file("notes_final.txt")            # moves into workspace/archive/

    # Try deleting a file that does NOT exist, to show error handling works
    delete_file("does_not_exist.txt")

    # Delete the CSV to clean up (comment this out if you want to keep it)
    delete_file("tasks.csv")

    print("\n[DONE] File automation demo finished. Check the 'workspace' folder.")


if __name__ == "__main__":
    main()
