import io
from PIL import Image

def process_album_art(image_path: str, size: int = 600) -> bytes:
    """
    Loads an image, crops it to a 1:1 center square, resizes it to size x size,
    converts it to RGB, and returns its JPEG bytes.
    """
    img = Image.open(image_path)
    
    # Crop to 1:1
    w, h = img.size
    if w != h:
        min_dim = min(w, h)
        left = (w - min_dim) / 2
        top = (h - min_dim) / 2
        right = (w + min_dim) / 2
        bottom = (h + min_dim) / 2
        img = img.crop((left, top, right, bottom))
    
    # Resize
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    
    # Convert to RGB (to drop alpha and ensure jpeg compatibility)
    img = img.convert("RGB")
    
    out_stream = io.BytesIO()
    img.save(out_stream, format="JPEG", quality=90)
    return out_stream.getvalue()


def image_to_ansi(image_data: bytes, width: int = 40) -> str:
    """
    Converts image bytes to an ANSI string using half-block characters
    so it can be displayed nicely in the terminal.
    """
    if not image_data:
        return "[No Album Art]"

    try:
        img = Image.open(io.BytesIO(image_data))
    except Exception:
        return "[Invalid Image]"
        
    img = img.convert("RGB")
    
    # To maintain a 1:1 aspect ratio visually, we resize the image to (width, width)
    # because the loop will consume 2 pixels vertically per line, resulting in width/2 lines.
    # A character cell is ~1:2 width:height, so width/2 lines is perfectly square.
    img = img.resize((width, width), Image.Resampling.LANCZOS)
    
    ansi_lines = []
    for y in range(0, width, 2):
        line = ""
        for x in range(width):
            r1, g1, b1 = img.getpixel((x, y))
            if y + 1 < width:
                r2, g2, b2 = img.getpixel((x, y + 1))
            else:
                r2, g2, b2 = 0, 0, 0
                
            # Foreground is upper pixel (▀), Background is lower pixel
            line += f"\033[38;2;{r1};{g1};{b1}m\033[48;2;{r2};{g2};{b2}m▀"
        
        line += "\033[0m" # Reset at end of line
        ansi_lines.append(line)
        
    return "\n".join(ansi_lines)
