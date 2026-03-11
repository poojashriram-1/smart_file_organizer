import os
import shutil
from datetime import datetime

# Folder to organize
SOURCE_FOLDER = r"C:\Users\Dell\Downloads"

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "CSVs": [".csv"],
    "Documents": [".doc", ".docx", ".txt"],
}

# Logging system
def log_action(message):
    with open("organizer_log.txt", "a",  encoding="utf-8") as log:
        log.write(message + "\n")


# Duplicate filename handler
def get_unique_filename(folder, filename):

    name, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename

    while os.path.exists(os.path.join(folder, new_filename)):
        new_filename = f"{name}_{counter}{ext}"
        counter += 1

    return new_filename


# Backup folder
def create_backup():

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_folder = f"{SOURCE_FOLDER}_backup_{timestamp}"

    shutil.copytree(SOURCE_FOLDER, backup_folder)

    print("Backup created:", backup_folder)
    log_action(f"Backup created: {backup_folder}")


# Organize files
def organize_files():

    for filename in os.listdir(SOURCE_FOLDER):

        file_path = os.path.join(SOURCE_FOLDER, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()
            moved = False

            for folder, extensions in FILE_TYPES.items():

                if extension in extensions:

                    file_time = os.path.getmtime(file_path)
                    date_folder = datetime.fromtimestamp(file_time).strftime("%Y-%m")

                    folder_path = os.path.join(SOURCE_FOLDER, folder, date_folder)

                    os.makedirs(folder_path, exist_ok=True)

                    filename = get_unique_filename(folder_path, filename)

                    shutil.move(file_path, os.path.join(folder_path, filename))

                    msg = f"Moved {filename} to {folder}/{date_folder}"
                    print(msg)
                    log_action(msg)

                    moved = True
                    break

            if not moved:

                other_folder = os.path.join(SOURCE_FOLDER, "Others")
                os.makedirs(other_folder, exist_ok=True)

                filename = get_unique_filename(other_folder, filename)

                shutil.move(file_path, os.path.join(other_folder, filename))

                msg = f"Moved {filename} to Others"
                print(msg)
                log_action(msg)


if __name__ == "__main__":

    create_backup()
    organize_files()