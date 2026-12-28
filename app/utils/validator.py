from PIL import Image, UnidentifiedImageError

# Utility functions for checking image validity and size
def check_image(path):
    try:
        with Image.open(path) as img:
            if img.format not in {"JPEG", "PNG", "WEBP"}:
                return f"unsupported format: {img.format}"
            if min(img.size) < 200:
                return "image too small"
            img.load()  # full decode, catches truncated files
    except FileNotFoundError:
        return "file not found"
    except UnidentifiedImageError:
        return "not an image"
    except (OSError, SyntaxError, Image.DecompressionBombError) as e:
        return f"corrupt or unsafe: {e}"
    return None