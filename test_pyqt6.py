import sys
from PyQt6.QtWidgets import QApplication,QWidget, QLabel

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("PyQt6 Test Window")
window.resize(300, 200)

label = QLabel("Hello, PyQt6!", parent=window)
label.move(100, 80)

window.show()

sys.exit(app.exec())