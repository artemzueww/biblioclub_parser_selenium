import os
import subprocess

def add_ocr_to_pdf(pdf_file):
    """Add OCR to PDF file, replace original with searchable version"""
    if not os.path.exists(pdf_file):
        print(f"[ERROR] File {pdf_file} not found.")
        return False

    # Check ocrmypdf
    try:
        subprocess.run(["ocrmypdf", "--version"], capture_output=True, check=True)
    except:
        print("[ERROR] ocrmypdf not installed. Install: pip install ocrmypdf")
        print("Also install tesseract and languages.")
        return False

    print("[INFO] OCR in progress (may take time)...")
    cmd = [
        "ocrmypdf",
        "--language", "rus+eng",
        "--output-type", "pdfa",
        "--force-ocr",
        pdf_file,
        pdf_file
    ]
    try:
        subprocess.run(cmd, check=True)
        print(f"[OK] Searchable PDF created: {pdf_file}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] OCR failed: {e}")
        return False

if __name__ == "__main__":
    # Legacy mode
    add_ocr_to_pdf("book.pdf")