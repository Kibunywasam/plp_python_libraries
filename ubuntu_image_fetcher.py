
import requests
import os
from urllib.parse import urlparse
import hashlib
from pathlib import Path

# Define global constants
FETCH_DIR = "Fetched_Images"
DOWNLOAD_LOG = os.path.join(FETCH_DIR, ".downloaded_hashes")  # Hidden log file for duplicates


def create_fetch_directory():
    """Create the Fetched_Images directory if it doesn't exist."""
    os.makedirs(FETCH_DIR, exist_ok=True)
    print(f" Ensured directory exists: {FETCH_DIR}")


def initialize_download_log():
    """Initialize or load the hash log to prevent duplicate downloads."""
    if not os.path.exists(DOWNLOAD_LOG):
        open(DOWNLOAD_LOG, 'w').close()  # Create empty file if missing
    # Read already downloaded hashes
    with open(DOWNLOAD_LOG, 'r') as f:
        return set(line.strip() for line in f if line.strip())


def compute_file_hash(content):
    """Compute SHA-256 hash of image content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()


def extract_filename_from_url(url):
    """Extract filename from URL; fallback to generic name if none found."""
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    
    # If no filename or extension is missing, assign default with .jpg
    if not filename or '.' not in filename:
        return "downloaded_image.jpg"
    
    # Ensure valid image extension (case-insensitive)
    valid_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg'}
    ext = os.path.splitext(filename)[1].lower()
    if ext not in valid_extensions:
        filename = os.path.splitext(filename)[0] + ".jpg"
    
    return filename


def is_duplicate(content):
    """Check if image has been downloaded before using SHA-256 hash."""
    file_hash = compute_file_hash(content)
    downloaded_hashes = initialize_download_log()
    return file_hash in downloaded_hashes


def log_download_hash(content):
    """Record the hash of a successfully downloaded image to prevent repeats."""
    file_hash = compute_file_hash(content)
    with open(DOWNLOAD_LOG, 'a') as f:
        f.write(file_hash + '\n')


def fetch_image(url):
    """
    Fetch an image from a URL, validate response, and save it safely.
    Returns True if successful, False otherwise.
    """
    try:
        print(f"\n Fetching image from: {url}")

        # Set headers to mimic a real browser (respectful access)
        headers = {
            "User-Agent": "Mozilla/5.0 (Ubuntu; Linux x86_64) Ubuntu Image Fetcher v1.0",
            "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://github.com/yourusername/ubuntu_requests"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        #  Validate Content-Type is an image
        content_type = response.headers.get("Content-Type", "")
        if not any(ct in content_type.lower() for ct in ["image/", "application/octet-stream"]):
            print(f"✗ Invalid content type: {content_type}. Skipping non-image resource.")
            return False

        #  Check content length (avoid massive files)
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 10 * 1024 * 1024:  # 10 MB limit
            print("✗ File too large (>10MB). Skipping for safety.")
            return False

        # Check for duplicates
        if is_duplicate(response.content):
            print("✓ Already downloaded this image. Skipping to respect bandwidth.")
            return True

        # Extract and sanitize filename
        filename = extract_filename_from_url(url)
        filepath = os.path.join(FETCH_DIR, filename)

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        # Log download to prevent duplicates
        log_download_hash(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return True

    except requests.exceptions.Timeout:
        print("✗ Connection timed out. The server may be slow or unreachable.")
    except requests.exceptions.ConnectionError:
        print("✗ Network connection failed. Please check your internet.")
    except requests.exceptions.HTTPError as e:
        status_code = response.status_code
        if status_code == 404:
            print("✗ 404 Not Found: The image URL does not exist.")
        elif status_code == 403:
            print("✗ 403 Forbidden: Access denied by server. Respect their policy.")
        else:
            print(f"✗ HTTP Error {status_code}: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Request failed: {e}")
    except PermissionError:
        print("✗ Permission denied: Cannot write to Fetched_Images directory.")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

    return False


def main():
    """Main function: Prompt user, fetch image, apply Ubuntu principles."""
    print("=" * 60)
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("‘I am because we are.’ – Ubuntu Philosophy")
    print("=" * 60)

    create_fetch_directory()

    url = input("\nPlease enter the image URL: ").strip()

    if not url:
        print("✗ No URL provided. Exiting.")
        return

    success = fetch_image(url)

    if success:
        print("\nConnection strengthened. Community enriched.")
    else:
        print("\nNo image was saved. Please try another URL with care.")


if __name__ == "__main__":
    main()