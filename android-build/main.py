import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QSizePolicy
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPainter, QColor, QLinearGradient, QPen

from ui.orb_widget import OrbWidget
from ui.mic_visualizer import MicVisualizer
from effects.particle_engine import ParticleEngine
from effects.signature_widget import SignatureWidget


class MayaMobile(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MAYA AI")
        self.setStyleSheet("background-color: #050510;")

        self.phase = 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 20, 14, 12)
        layout.setSpacing(12)

        title = QLabel("M A Y A")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            color: #00eaff;
            font-size: 30px;
            font-weight: bold;
            letter-spacing: 5px;
        """)
        layout.addWidget(title)

        subtitle = QLabel("PERSONAL AI INTERFACE")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("""
            color: #6688aa;
            font-size: 10px;
            letter-spacing: 3px;
        """)
        layout.addWidget(subtitle)

        self.orb = OrbWidget()
        self.orb.base_radius = 110
        self.orb.current_radius = 110
        self.orb.setMinimumHeight(300)
        self.orb.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )
        layout.addWidget(self.orb, 5)

        self.status = QLabel("● MAYA SYSTEM ONLINE")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("""
            color: #00ff99;
            font-size: 13px;
            font-weight: bold;
            padding: 8px;
        """)
        layout.addWidget(self.status)

        self.visualizer = MicVisualizer()
        self.visualizer.setFixedHeight(100)
        layout.addWidget(self.visualizer)

        footer = QLabel("NEURAL INTERFACE  •  ANDROID")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""
            color: #447799;
            font-size: 10px;
            padding: 8px;
            letter-spacing: 2px;
        """)
        layout.addWidget(footer)

        self.signature = SignatureWidget(self)
        self.signature.text = "MAYA AI"

        self.particles = ParticleEngine(self)
        self.particles.setAttribute(
            Qt.WA_TransparentForMouseEvents
        )
        self.particles.setAttribute(
            Qt.WA_TranslucentBackground
        )
        self.particles.lower()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        self.phase += 1
        self.update()

    def resizeEvent(self, event):
        super().resizeEvent(event)

        self.particles.setGeometry(self.rect())
        self.signature.setGeometry(
            self.width() - 125,
            self.height() - 28,
            115,
            22
        )

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        gradient = QLinearGradient(
            0, 0, self.width(), self.height()
        )
        gradient.setColorAt(0, QColor(3, 5, 20))
        gradient.setColorAt(0.5, QColor(5, 18, 42))
        gradient.setColorAt(1, QColor(2, 4, 15))

        painter.fillRect(self.rect(), gradient)

        pulse = int(
            120 + 80 * abs(__import__("math").sin(self.phase * 0.025))
        )

        pen = QPen(QColor(0, 200, 255, pulse), 2)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRoundedRect(
            self.rect().adjusted(4, 4, -4, -4),
            14, 14
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MayaMobile()
    window.showFullScreen()

    sys.exit(app.exec())
