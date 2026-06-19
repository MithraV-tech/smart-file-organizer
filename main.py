
import os
import shutil

# 👉 CHANGE THIS PATH (IMPORTANT)
source_folder = "C:/Users/Mithra/OneDrive/PROJECTS/smart-file-organizer/test_files"

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"]
}

# Counter
count = 0

# Create folders if they don't exist
for folder in file_types:
    folder_path = os.path.join(source_folder, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Move files
for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    # Skip folders (important!)
    if os.path.isdir(file_path):
        continue

    for folder, extensions in file_types.items():
        if any(file.lower().endswith(ext) for ext in extensions):
            destination = os.path.join(source_folder, folder, file)

            # Avoid overwrite
            if not os.path.exists(destination):
                shutil.move(file_path, destination)
                print(f"Moved: {file} → {folder}")
                count += 1
            break

print(f"\n✅ Total files moved: {count}")