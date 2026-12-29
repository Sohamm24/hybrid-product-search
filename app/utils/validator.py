import io
import urllib.request
from urllib.parse import urlparse
from PIL import Image, UnidentifiedImageError

# Utility function for checking image validity 
def validate_image(url: str, timeout: int = 5) -> bool:
     # 1. Validate URL syntax and ensure it uses HTTPS
    if not isinstance(url, str):
        return False
    parsed = urlparse(url.strip())
    if parsed.scheme != "https" or not parsed.netloc:
        return False

    try:
        # 2. Fetch the image with a User-Agent header and timeout
        req = urllib.request.Request(
            url.strip(),
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status != 200:
                return False
            image_bytes = response.read()

        # 3. Verify image integrity with Pillow
        with Image.open(io.BytesIO(image_bytes)) as img:
            img.verify()  # Checks for broken/corrupted image data

        return True

    except (UnidentifiedImageError, OSError, ValueError, Exception):
        # Catches bad URLs, timeouts, 404/403 HTTP errors, and corrupt images
        return False