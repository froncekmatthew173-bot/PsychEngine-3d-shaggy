import os
import shutil

SOURCE = r"C:\Users\mattf\Downloads\New folder (6)\3d-shaggy-fnf-plus-extra-characters"
TARGET = r"C:\Users\mattf\Downloads\New folder (6)\3d-shaggy-fnf-plus-extra-characters\Merged-PsychEngine"

def merge_folders(src, dst):
    for root, dirs, files in os.walk(src):
        rel_path = os.path.relpath(root, src)
        target_dir = os.path.join(dst, rel_path)

        os.makedirs(target_dir, exist_ok=True)

        for file in files:
            src_file = os.path.join(root, file)
            dst_file = os.path.join(target_dir, file)

            # overwrite version
            shutil.copy2(src_file, dst_file)
            print(f"Merged: {dst_file}")

merge_folders(SOURCE, TARGET)

print("Merge complete.")