# core/player.py
from services.audio_service import AudioService

class Player:
    def __init__(self):
        self.audio = AudioService()

    def load(self, file_path):
        self.audio.load(file_path)

    def play(self):
        self.audio.play()

    def pause(self):
        self.audio.pause()

    def stop(self):
        self.audio.stop()
