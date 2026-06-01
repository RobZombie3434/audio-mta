#!/usr/bin/env python3
import sys
from audio_mta.app import AudioMetaApp

def main():
    try:
        app = AudioMetaApp()
        app.run()
    except KeyboardInterrupt:
        sys.exit(0)

if __name__ == "__main__":
    main()
