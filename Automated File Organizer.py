# Automated File Organizer
# Importing required libraries
import os
import shutil

# Define the folder you want to organize
source_folder = r"C:\Users\YourUsername\Downloads"   # Change this path

# Define categories and their extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Compressed": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"],
    "Others": []  # For uncategorized files
}

# Create folders if they don’t exist
for folder in file_types.keys():
    folder_path = os.path.join(source_folder, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Function to organize files
def organize_files():
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for folder, extensions in file_types.items():
            if ext in extensions:
                shutil.move(file_path, os.path.join(source_folder, folder, filename))
                print(f"Moved: {filename} → {folder}")
                moved = True
                break

        # If extension not found, move to "Others"
        if not moved:
            shutil.move(file_path, os.path.join(source_folder, "Others", filename))
            print(f"Moved: {filename} → Others")

# Run the organizer
if __name__ == "__main__":
    organize_files()
    print("✅ File organization completed successfully!")
