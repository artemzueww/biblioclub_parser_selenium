import time
import os
import base64
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

def is_valid_image(data):
    """Check if data is valid image by magic bytes"""
    png_sig = b'\x89PNG\r\n\x1a\n'
    jpeg_sig = b'\xff\xd8'
    return data.startswith(png_sig) or data.startswith(jpeg_sig)

def download_book(url, output_dir):
    """Download book pages from biblioclub.ru"""
    driver = webdriver.Chrome()
    driver.get(url)
    input("[INFO] Authorize manually, then press Enter...")
    print("[INFO] Monitoring new images. Scroll manually.")
    print("   To stop, press Ctrl+C in console.\n")

    os.makedirs(output_dir, exist_ok=True)
    seen_srcs = set()
    idx = 1

    try:
        while True:
            try:
                # Get all image src through JS
                src_list = driver.execute_script("""
                    return Array.from(document.querySelectorAll('.book-page img')).map(img => img.src);
                """)
                for src in src_list:
                    if not src or src in seen_srcs or 'a4.png' in src:
                        continue
                    seen_srcs.add(src)
                    cookies = {c['name']: c['value'] for c in driver.get_cookies()}
                    if save_image(src, idx, cookies, output_dir):
                        idx += 1
                time.sleep(0.8)
            except Exception as e:
                print(f"[WARNING] Temporary error: {e}")
                time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n[STOP] Stopped by user. Saved unique images: {idx-1}")
        return True
    finally:
        driver.quit()
    return True

def save_image(src, idx, cookies, output_dir):
    """Save image, return True on success"""
    if src.startswith('data:image'):
        header, b64_data = src.split(',', 1)
        img_data = base64.b64decode(b64_data)
        ext = 'png' if 'png' in header else 'jpg'
    elif src.startswith('http'):
        resp = requests.get(src, cookies=cookies, timeout=30)
        if resp.status_code != 200:
            print(f"[ERROR] HTTP {resp.status_code} for {src[:80]}...")
            return False
        img_data = resp.content
        ext = src.split('.')[-1].split('?')[0]
    else:
        return False
    
    # Validate image content
    if not is_valid_image(img_data):
        print(f"[ERROR] Invalid image content for {src}")
        return False
    
    filename = os.path.join(output_dir, f"page_{idx:03d}.{ext}")
    with open(filename, 'wb') as f:
        f.write(img_data)
    print(f"[OK] Saved image #{idx}")
    return True

if __name__ == "__main__":
    # Legacy mode
    download_book("https://biblioclub.ru/index.php?page=book_view_red&book_id=725651", "book_pages")