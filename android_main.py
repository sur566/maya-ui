import sys
from PySide6.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt

class MayaMobile(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MAYA AI")
        self.setStyleSheet("background-color: #050510; color: #00eaff;")

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("MAYA")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 42px; font-weight: bold; color: #00eaff;")

        status = QLabel("AI CORE INITIALIZING")
        status.setAlignment(Qt.AlignCenter)
        status.setStyleSheet("font-size: 16px; color: #00ff88;")

        layout.addWidget(title)
        layout.addWidget(status)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MayaMobile()
    window.showFullScreen()
    sys.exit(app.exec())
