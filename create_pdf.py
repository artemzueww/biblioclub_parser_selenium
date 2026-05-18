import os
import img2pdf
import re

def get_sorted_white_images(pages_dir):
    """Return sorted list of paths to *_white.png files"""
    files = [f for f in os.listdir(pages_dir) if f.endswith('_white.png')]
    # Sort by page number (page_001_white.png -> 1)
    def key_func(name):
        match = re.search(r'page_(\d+)_white\.png', name)
        return int(match.group(1)) if match else 0
    files.sort(key=key_func)
    return [os.path.join(pages_dir, f) for f in files]

def create_pdf_from_images(pages_dir, output_file):
    """Create PDF from images in pages directory"""
    images = get_sorted_white_images(pages_dir)
    if not images:
        print(f"[ERROR] No *_white.png files found in {pages_dir}")
        return False

    print(f"Found {len(images)} pages. Creating PDF...")
    pdf_data = img2pdf.convert(images)
    if pdf_data is None:
        print("[ERROR] Failed to create PDF data")
        return False
    
    with open(output_file, "wb") as f:
        f.write(pdf_data)
    print(f"[OK] PDF created: {output_file}")
    return True

if __name__ == "__main__":
    # Legacy mode
    create_pdf_from_images("book_pages", "book.pdf")