from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton
from PySide6.QtCore import Qt, QTimer
from widgets.camera_widget import CameraWidget

FPS = 30  # Frames por segundo para actualizar la cámara

class FullscreenView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

        self.camera_widget = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)

        layout = QVBoxLayout(self)

        # Barra superior
        top_bar = QHBoxLayout()
        btn_back = QPushButton("Salir de pantalla completa")
        btn_back.setFixedHeight(40)
        btn_back.clicked.connect(self.exit_fullscreen)
        top_bar.addWidget(btn_back)
        layout.addLayout(top_bar)

    def set_camera(self, camera_widget: CameraWidget):
        """Clona el CameraWidget para Fullscreen sin perder el de GeneralView"""
        layout = self.layout()

        # Quitamos cualquier cámara anterior si existiera
        if self.camera_widget is not None:
            layout.removeWidget(self.camera_widget)
            self.camera_widget.stop()
            self.camera_widget.deleteLater()  # eliminamos el clon anterior

        # Creamos un clon que comparte el CameraController subyacente
        self.camera_widget = CameraWidget(camera_widget.camera_controller)

        # Configuramos la IA para fullscreen
        self.camera_widget.detect_enabled = True
        self.camera_widget.traj_enabled = False
        self.camera_widget.heat_enabled = False

        # Agregamos al layout
        layout.addWidget(self.camera_widget)

        # Arrancamos el timer para actualizar la cámara a FPS constantes
        self.timer.start(int(1000 / FPS))

    def update_frame(self):
        """Llama al update_frame del CameraWidget para mostrar la cámara"""
        if self.camera_widget is not None:
            self.camera_widget.update_frame()

    def exit_fullscreen(self):
        """Salir de pantalla completa y volver a la vista general"""
        if self.camera_widget is not None:
            self.timer.stop()
        self.main_window.show_general()
