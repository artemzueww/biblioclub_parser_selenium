import os
from PIL import Image

OUTPUT_SUFFIX = "_white.png"  # suffix for processed files

def add_white_background(input_path, output_path):
    """Add white background to PNG and save result"""
    img = Image.open(input_path).convert("RGBA")
    white_bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
    combined = Image.alpha_composite(white_bg, img)
    combined.convert("RGB").save(output_path)
    print(f"[OK] Processed: {os.path.basename(input_path)} -> {os.path.basename(output_path)}")
    return True

def add_background(pages_dir):
    """Add white background to all PNG files in pages directory"""
    # Get all PNG files, excluding already processed
    files = [f for f in os.listdir(pages_dir) if f.endswith('.png') and not f.endswith(OUTPUT_SUFFIX)]
    if not files:
        print("[ERROR] No PNG files to process.")
        return False

    print(f"Found files: {len(files)}")
    processed = 0
    for f in files:
        input_path = os.path.join(pages_dir, f)
        base_name = os.path.splitext(f)[0]
        output_name = base_name + OUTPUT_SUFFIX
        output_path = os.path.join(pages_dir, output_name)

        # Skip if output file already exists
        if os.path.exists(output_path):
            print(f"[SKIP] Already exists: {output_name}")
            continue

        if add_white_background(input_path, output_path):
            processed += 1

    if processed == 0:
        print("Nothing processed.")
        return False

    # Ask whether to delete original files
    answer = input(f"\nProcessed {processed} files. Delete original PNG files (without _white)? (y/N): ").strip().lower()
    if answer in ('y', 'yes'):
        deleted = 0
        for f in files:
            input_path = os.path.join(pages_dir, f)
            # Additional check: delete only if corresponding _white file exists
            base = os.path.splitext(f)[0]
            white_file = base + OUTPUT_SUFFIX
            if os.path.exists(os.path.join(pages_dir, white_file)):
                os.remove(input_path)
                print(f"[DEL] Removed: {f}")
                deleted += 1
        print(f"Deleted {deleted} original files.")
    else:
        print("Original files kept.")

    print("Done!")
    return True

if __name__ == "__main__":
    # Legacy mode
    add_background("book_pages")