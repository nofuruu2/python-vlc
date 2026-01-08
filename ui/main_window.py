# ui/main_window.py
from PyQt6.QtWidgets import (
    QWidget,
    QPushButton,
    QFileDialog,
    QLabel,
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon


from core.player import Player


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Window setup
        self.setWindowTitle("Auralis")
        self.setFixedSize(275, 116)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.player = Player()

        # Background
        self.bg = QLabel(self)
        self.bg.setPixmap(QPixmap("assets/skins/classic/bg_main.png"))
        self.bg.move(0, 0)
        self.bg.lower()  # pastikan background di belakang

        # Buttons (absolute position)
        self.btn_play = self.create_button("assets/skins/classic/btn_play.png", 16, 88)
        self.btn_pause = self.create_button(
            "assets/skins/classic/btn_pause.png", 39, 88
        )
        self.btn_stop = self.create_button("assets/skins/classic/btn_stop.png", 62, 88)
        self.btn_open = self.create_button("assets/skins/classic/btn_open.png", 240, 88)

        # Signals
        self.btn_open.clicked.connect(self.open_file)
        self.btn_play.clicked.connect(self.player.play)
        self.btn_pause.clicked.connect(self.player.pause)
        self.btn_stop.clicked.connect(self.player.stop)

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Music",
            "",
            "Audio Files (*.mp3 *.wav *.flac)",
        )
        if file_path:
            self.player.load(file_path)

    def create_button(self, img_path: str, x: int, y: int) -> QPushButton:
        btn = QPushButton(self)

        pixmap = QPixmap(img_path)
        btn.setIcon(pixmap)
        btn.setIconSize(pixmap.size())
        btn.setFixedSize(pixmap.size())

        btn.setStyleSheet(
            """
            QPushButton {
                border: none;
                background: transparent;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 20);
            }
        """
        )

        btn.move(x, y)
        return btn
