from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PySide6.QtCore import Qt

class DetailView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

        layout = QVBoxLayout(self)

        # Barra superior
        top_bar = QHBoxLayout()
        btn_back = QPushButton("Volver")
        btn_back.clicked.connect(self.main_window.show_general)
        top_bar.addWidget(btn_back)
        top_bar.addWidget(QPushButton("Desconectar"))
        layout.addLayout(top_bar)

        # Cámara grande
        camera = QLabel("CÁMARA EN DETALLE\n[ VÍDEO ]")
        camera.setAlignment(Qt.AlignCenter)
        camera.setStyleSheet("border: 2px solid black;")
        layout.addWidget(camera)

        # Barra inferior
        bottom_bar = QHBoxLayout()
        bottom_bar.addWidget(QPushButton("Track"))
        bottom_bar.addWidget(QPushButton("Heatmap"))
        bottom_bar.addWidget(QPushButton("Pausa"))
        layout.addLayout(bottom_bar)
