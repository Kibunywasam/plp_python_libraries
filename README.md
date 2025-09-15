#  Ubuntu Image Fetcher  
> *“I am because we are.”* — Ubuntu Philosophy

A mindful, respectful Python tool that connects you to the global digital community by fetching and organizing images from the web — with care, safety, and intention.

---

##  Purpose

In the spirit of **Ubuntu**,  
It fetches images thoughtfully, avoids waste, prevents duplicates, and saves them in an organized space — turning random web links into shared treasures.



---

##  Features

| Feature | Description |
|--------|-------------|
|  **Organized Storage** | All images saved in `Fetched_Images/` directory — clean, accessible, ready to share. |
|  **Smart Filename Handling** | Extracts original filenames from URLs; safely defaults to `downloaded_image.jpg` if none found. |
|  **Safety First** | Blocks non-image content (e.g., HTML pages), files >10MB, and invalid extensions. |
|  **No Duplicates** | Uses SHA-256 hashing to detect and skip already-downloaded images — respects bandwidth and storage. |
|  **Respectful Access** | Includes custom `User-Agent` and headers to identify the tool politely to servers. |
|  **Graceful Error Handling** | Never crashes. Explains issues like 404s, timeouts, or permission errors clearly. |
|  **Download Log** | Hidden `.downloaded_hashes` file tracks what’s been fetched — safe, portable, persistent. |

---

##  How to Use

1. **Install dependencies** (if not already installed):
   ```bash
   pip install requests
