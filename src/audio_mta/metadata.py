import os
from mutagen.id3 import ID3, TIT2, TPE1, TDRC, APIC, error
import mutagen

def load_metadata(file_path: str):
    """
    Returns a dictionary of the current metadata: title, artist, date, and album_art.
    """
    if not os.path.exists(file_path):
        return None
        
    try:
        audio = ID3(file_path)
    except error:
        # No ID3 tag found, return empty
        return {"title": "", "artist": "", "date": "", "album_art": None}
        
    meta = {
        "title": audio.get("TIT2").text[0] if audio.get("TIT2") else "",
        "artist": audio.get("TPE1").text[0] if audio.get("TPE1") else "",
        "date": audio.get("TDRC").text[0].get_text() if audio.get("TDRC") else "",
        "album_art": None
    }
    
    # Find the album art (APIC frame)
    for key in audio.keys():
        if key.startswith("APIC:"):
            meta["album_art"] = audio[key].data
            break
            
    return meta

def save_metadata(file_path: str, meta: dict):
    """
    Saves the metadata dictionary back to the MP3 file.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError("MP3 file not found.")

    try:
        audio = ID3(file_path)
    except error:
        # If no ID3 tag, create one
        audio = ID3()

    # Apply textual metadata
    if "title" in meta:
        audio.add(TIT2(encoding=3, text=meta["title"]))
    if "artist" in meta:
        audio.add(TPE1(encoding=3, text=meta["artist"]))
    if "date" in meta:
        audio.add(TDRC(encoding=3, text=str(meta["date"])))
        
    # Handle Album Art
    if "album_art" in meta and meta["album_art"]:
        # Remove any existing APIC frames
        frames_to_remove = [key for key in audio.keys() if key.startswith("APIC")]
        for key in frames_to_remove:
            audio.delall(key)
            
        audio.add(APIC(
            encoding=3,         # UTF-8
            mime='image/jpeg',
            type=3,             # 3 is for the cover (front)
            desc='Cover',
            data=meta["album_art"]
        ))
        
    audio.save(file_path, v2_version=3)
