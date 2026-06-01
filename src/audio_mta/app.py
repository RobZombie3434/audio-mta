import os
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Input, RichLog, Static
from textual.reactive import reactive

from audio_mta.metadata import load_metadata, save_metadata
from audio_mta.image_utils import process_album_art, image_to_ansi

INSTRUCTIONS = """
[b]Welcome to AudioMeta CLI![/b]

[b]Available Commands:[/b]
- [cyan]load <path_to_mp3>[/cyan]     : Load an MP3 file
- [cyan]set title <text>[/cyan]       : Set the Title
- [cyan]set artist <text>[/cyan]      : Set the Artist
- [cyan]set date <text>[/cyan]        : Set the Date Recorded (e.g. 2023)
- [cyan]load art <path_to_img>[/cyan] : Load and standardise album art
- [cyan]save[/cyan]                   : Save changes to the MP3 file
- [cyan]quit[/cyan]                   : Exit the application
"""

class PreviewPane(Static):
    meta_title = reactive("No Title")
    meta_artist = reactive("No Artist")
    meta_date = reactive("No Date")
    ansi_art = reactive("[No Album Art]")

    def render(self) -> str:
        return f"""[b]Visual Preview[/b]
----------------------

{self.ansi_art}

[b]Title:[/b] {self.meta_title}
[b]Artist:[/b] {self.meta_artist}
[b]Date:[/b] {self.meta_date}
"""

class AudioMetaApp(App):
    CSS = """
    Screen {
        layout: horizontal;
    }
    #left_pane {
        width: 1fr;
        height: 100%;
        border-right: solid white;
    }
    #right_pane {
        width: 1fr;
        height: 100%;
        padding: 1 2;
    }
    #log {
        height: 1fr;
    }
    #input {
        dock: bottom;
    }
    """

    def __init__(self):
        super().__init__()
        self.current_file = None
        self.meta = {"title": "", "artist": "", "date": "", "album_art": None}

    def compose(self) -> ComposeResult:
        with Horizontal():
            with Vertical(id="left_pane"):
                yield RichLog(id="log", highlight=True, markup=True)
                yield Input(placeholder="Enter a command...", id="input")
            
            self.preview = PreviewPane(id="right_pane")
            yield self.preview

    def on_mount(self) -> None:
        log = self.query_one(RichLog)
        log.write(INSTRUCTIONS)
        self.query_one(Input).focus()

    def update_preview(self):
        self.preview.meta_title = self.meta.get("title", "No Title")
        self.preview.meta_artist = self.meta.get("artist", "No Artist")
        self.preview.meta_date = self.meta.get("date", "No Date")
        # Convert image bytes to ANSI string
        art_bytes = self.meta.get("album_art")
        if art_bytes:
            self.preview.ansi_art = image_to_ansi(art_bytes, width=30)
        else:
            self.preview.ansi_art = "[No Album Art]"

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        command = event.value.strip()
        event.input.value = ""
        log = self.query_one(RichLog)
        
        if not command:
            return

        log.write(f"> {command}")
        parts = command.split()
        cmd = parts[0].lower()

        if cmd == "quit" or cmd == "exit":
            self.exit()
            
        elif cmd == "load":
            if len(parts) >= 3 and parts[1].lower() == "art":
                path = " ".join(parts[2:])
                if os.path.exists(path):
                    try:
                        log.write("Processing image... (cropping to 1:1 & formatting)")
                        art_bytes = process_album_art(path, size=600)
                        self.meta["album_art"] = art_bytes
                        self.update_preview()
                        log.write("[green]Album art loaded and formatted successfully![/green]")
                    except Exception as e:
                        log.write(f"[red]Error processing image: {e}[/red]")
                else:
                    log.write(f"[red]Error: Image not found at {path}[/red]")
            elif len(parts) >= 2:
                path = " ".join(parts[1:])
                if os.path.exists(path) and path.lower().endswith(".mp3"):
                    self.current_file = path
                    self.meta = load_metadata(path)
                    self.update_preview()
                    log.write(f"[green]Successfully loaded {path}[/green]")
                else:
                    log.write(f"[red]Error: File not found or not an MP3: {path}[/red]")
            else:
                log.write("[red]Error: Missing path.[/red] Usage: load <path_to_mp3> OR load art <path_to_img>")

        elif cmd == "set":
            if len(parts) < 3:
                log.write("[red]Error: Invalid set command.[/red]")
                return
            field = parts[1].lower()
            value = " ".join(parts[2:])
            
            if field in ["title", "artist", "date"]:
                self.meta[field] = value
                self.update_preview()
                log.write(f"[green]Set {field} to '{value}'[/green]")
            else:
                log.write(f"[red]Error: Unknown field '{field}'[/red]")
                
        elif cmd == "save":
            if not self.current_file:
                log.write("[red]Error: No MP3 file loaded to save.[/red]")
                return
            try:
                save_metadata(self.current_file, self.meta)
                log.write("[green]Successfully saved metadata to MP3![/green]")
            except Exception as e:
                log.write(f"[red]Error saving: {e}[/red]")

        else:
            log.write("[red]Error: Unknown command. Type 'quit' to exit.[/red]")

if __name__ == "__main__":
    app = AudioMetaApp()
    app.run()
