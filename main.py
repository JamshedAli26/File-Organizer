import os
import shutil

# 🔹 Path to the folder you want to organize
folder_path = r"D:\Users\Downloads"  # <-- change this to your folder path

# 🔹 Define categories and their file extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Scripts": [".py", ".js", ".html", ".css"]
}

# ✅ Create category folders if they don't exist and move files
for filename in os.listdir():
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for folder, extensions in file_types.items():
            if ext in extensions:
                target_folder = os.path.join(folder_path, folder)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Moved {filename} to {folder}/")
                moved = True
                break

        # If no match, move to "Others"
        if not moved:
            other_folder = os.path.join(folder_path, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Moved {filename} to Others/")
