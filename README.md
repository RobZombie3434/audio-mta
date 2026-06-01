# AudioMeta (audio-mta)

A cross-platform Terminal User Interface (TUI) to dynamically edit MP3 metadata and format album art directly in your terminal. It features a split-screen view with a live rendering of the album cover via ANSI terminal graphics.

## Features
- **Interactive UI**: Split screen interface using Textual.
- **Universal Album Art Formatting**: Automatically crops images to a 1:1 square, resizes to 600x600, and converts to JPEG (works perfectly on iOS, Android, macOS, Windows, Linux).
- **ANSI Rendering**: See the album cover inside your terminal before saving.
- **MP3 Tagging**: Robust reading and writing of ID3 tags via Mutagen.

## Installation

### Method 1: Homebrew (macOS / Linux)

You can install this directly via Homebrew from the tap:

```bash
brew install RobZombie3434/tap/audio-mta
```

### Method 2: pipx / pip (All Platforms)

```bash
pipx install git+https://github.com/RobZombie3434/audio-mta.git
# or
pip install git+https://github.com/RobZombie3434/audio-mta.git
```

## Usage
Simply type the command in your terminal:
```bash
audio-mta
```
