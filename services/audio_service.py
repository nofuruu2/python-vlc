# services/audio_service.py
import os
import vlc

VLC_PATH = r"C:\Program Files\VideoLAN\VLC"
os.add_dll_directory(VLC_PATH)

class AudioService:
    def __init__(self):
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()

    def load(self, file_path):
        media = self.instance.media_new(file_path)
        self.player.set_media(media)

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()
