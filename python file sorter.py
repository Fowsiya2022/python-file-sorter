# Automatic File Sorter

import os
import shutil

# Change this to your folder path
path = r"C:/Users/fowsi/Downloads/portwebsite/"

# Get all files in directory
files = os.listdir(path)

# Folder categories
folders = {
    "html files": [".html"],
    "image files": [".png", ".jpg", ".jpeg"],
    "text files": [".txt"]
}

# Create folders if they don’t exist
for folder in folders:
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Move files into correct folders
for file in files:
    file_path = os.path.join(path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    moved = False

    for folder, extensions in folders.items():
        for ext in extensions:
            if file.lower().endswith(ext):
                shutil.move(file_path, os.path.join(path, folder, file))
                moved = True
                break
        if moved:
            break

    if not moved:
        print(f"{file} not moved (unsupported file type)")