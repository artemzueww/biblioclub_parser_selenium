import os
import re
import shutil

def cleanup_pages(pages_dir):
    """Clean up .php files and rename pages sequentially"""
    # 1. Remove all .php files
    removed = 0
    for f in os.listdir(pages_dir):
        if f.endswith('.php'):
            os.remove(os.path.join(pages_dir, f))
            removed += 1
            print(f"[DEL] Removed: {f}")
    print(f"Removed {removed} PHP files.\n")

    # 2. Get PNG files list
    png_files = [f for f in os.listdir(pages_dir) if f.endswith('.png')]
    # Sort by numeric suffix (page_001.png -> 1)
    def extract_number(name):
        match = re.search(r'page_(\d+)\.png', name)
        return int(match.group(1)) if match else 0
    png_files.sort(key=extract_number)

    # 3. Rename sequentially
    temp_dir = os.path.join(pages_dir, "temp_rename")
    os.makedirs(temp_dir, exist_ok=True)

    for idx, old_name in enumerate(png_files, start=1):
        old_path = os.path.join(pages_dir, old_name)
        new_name = f"page_{idx:03d}.png"
        new_path = os.path.join(temp_dir, new_name)
        shutil.move(old_path, new_path)
        print(f"[OK] {old_name} -> {new_name}")

    # 4. Move back
    for f in os.listdir(temp_dir):
        shutil.move(os.path.join(temp_dir, f), os.path.join(pages_dir, f))
    os.rmdir(temp_dir)

    print(f"\n[OK] Done! Pages numbered from 1 to {len(png_files)}.")
    return True

if __name__ == "__main__":
    # Legacy mode
    cleanup_pages("book_pages")