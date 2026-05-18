#!/usr/bin/env python3
import argparse
import os
from pathlib import Path
import sys

from download import download_book
from cleanup import cleanup_pages
from add_bg import add_background
from create_pdf import create_pdf_from_images
from ocr import add_ocr_to_pdf

def parse_args():
    parser = argparse.ArgumentParser(description='Download book from biblioclub.ru and create searchable PDF')
    parser.add_argument('--work-dir', type=str, required=True, 
                       help='Absolute path to working directory where pages folder will be created')
    parser.add_argument('--output', type=str, default='result.pdf', 
                       help='Output PDF filename')
    parser.add_argument('--url', type=str, required=True, 
                       help='Book URL from biblioclub.ru')
    parser.add_argument('--skip-download', action='store_true',
                       help='Skip download step')
    parser.add_argument('--skip-cleanup', action='store_true',
                       help='Skip cleanup step')
    parser.add_argument('--skip-bg', action='store_true',
                       help='Skip background addition step')
    parser.add_argument('--skip-pdf', action='store_true',
                       help='Skip PDF creation step')
    parser.add_argument('--skip-ocr', action='store_true',
                       help='Skip OCR step')
    return parser.parse_args()

def main():
    args = parse_args()
    
    # Convert to Path objects
    work_dir = Path(args.work_dir)
    output_file = work_dir / args.output
    
    # Validate work directory
    if not work_dir.is_absolute():
        print("[ERROR] Work directory must be absolute path")
        return 1
    
    # Create pages directory
    pages_dir = work_dir / 'pages'
    pages_dir.mkdir(exist_ok=True)
    
    print(f"[INFO] Working directory: {work_dir}")
    print(f"[INFO] Pages directory: {pages_dir}")
    print(f"[INFO] Output file: {output_file}")
    
    try:
        # Step 1: Download pages
        if not args.skip_download:
            print("\n[STEP 1/5] Downloading pages...")
            if not download_book(args.url, pages_dir):
                print("[ERROR] Download failed")
                return 1
        else:
            print("[SKIP] Download step")
        
        # Step 2: Cleanup pages
        if not args.skip_cleanup:
            print("\n[STEP 2/5] Cleaning up pages...")
            if not cleanup_pages(pages_dir):
                print("[ERROR] Cleanup failed")
                return 1
        else:
            print("[SKIP] Cleanup step")
        
        # Step 3: Add white background
        if not args.skip_bg:
            print("\n[STEP 3/5] Adding white background...")
            if not add_background(pages_dir):
                print("[ERROR] Background addition failed")
                return 1
        else:
            print("[SKIP] Background addition step")
        
        # Step 4: Create PDF
        if not args.skip_pdf:
            print("\n[STEP 4/5] Creating PDF...")
            if not create_pdf_from_images(pages_dir, output_file):
                print("[ERROR] PDF creation failed")
                return 1
        else:
            print("[SKIP] PDF creation step")
        
        # Step 5: Add OCR
        if not args.skip_ocr:
            print("\n[STEP 5/5] Adding OCR to PDF...")
            if not add_ocr_to_pdf(output_file):
                print("[ERROR] OCR failed")
                return 1
        else:
            print("[SKIP] OCR step")
        
        # Cleanup intermediate files
        print("\n[CLEANUP] Removing intermediate files...")
        import shutil
        if pages_dir.exists():
            shutil.rmtree(pages_dir)
            print(f"[INFO] Removed directory: {pages_dir}")
        
        print(f"\n[SUCCESS] Book created: {output_file}")
        return 0
        
    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())