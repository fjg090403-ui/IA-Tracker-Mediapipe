from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QGridLayout
)
from PySide6.QtCore import Qt
from widgets.animated_button import AnimatedButton
from controllers.camera_controller import CameraController
from widgets.camera_widget import CameraWidget

BTN_WIDTH = 170
BTN_HEIGHT = 50


class GeneralView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

        self.cameras = []
        self.camera_widgets = []

        layout = QVBoxLayout(self)
        layout.setSpacing(30)
        layout.setContentsMargins(20, 20, 20, 20)

        # Barra superior
        top_bar = QHBoxLayout()
        top_bar.addStretch()

        btn_start = AnimatedButton("Iniciar")
        btn_start.setFixedSize(BTN_WIDTH, BTN_HEIGHT)
        btn_start.clicked.connect(self.start_cameras)
        top_bar.addWidget(btn_start)
        top_bar.addStretch()

        btn_stop = AnimatedButton("Detener")
        btn_stop.setFixedSize(BTN_WIDTH, BTN_HEIGHT)
        btn_stop.clicked.connect(self.stop_cameras)
        top_bar.addWidget(btn_stop)
        top_bar.addStretch()

        # Botón Fullscreen
        btn_full = AnimatedButton("Pantalla completa")
        btn_full.setFixedSize(180, BTN_HEIGHT)
        btn_full.clicked.connect(self.open_fullscreen)  # <-- ahora sí funciona
        top_bar.addWidget(btn_full)
        top_bar.addStretch()

        layout.addLayout(top_bar)

        # Grid de cámaras
        self.grid = QGridLayout()
        self.grid.setSpacing(20)
        layout.addLayout(self.grid)

        self.no_cameras = QLabel("No hay cámaras conectadas")
        self.no_cameras.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.no_cameras)

        # Barra inferior
        bottom_bar = QHBoxLayout()
        bottom_bar.addStretch()

        btn_traj = AnimatedButton("Trayectoria")
        btn_traj.setFixedSize(BTN_WIDTH, BTN_HEIGHT)
        btn_traj.clicked.connect(self.toggle_trajectory)
        bottom_bar.addWidget(btn_traj)
        bottom_bar.addStretch()

        btn_heat = AnimatedButton("Heatmap")
        btn_heat.setFixedSize(BTN_WIDTH, BTN_HEIGHT)
        btn_heat.clicked.connect(self.toggle_heatmap)
        bottom_bar.addWidget(btn_heat)
        bottom_bar.addStretch()

        btn_det = AnimatedButton("Detección")
        btn_det.setFixedSize(BTN_WIDTH, BTN_HEIGHT)
        btn_det.clicked.connect(self.toggle_detection)
        bottom_bar.addWidget(btn_det)
        bottom_bar.addStretch()

        layout.addLayout(bottom_bar)


        self.add_real_camera()

    # ──────────────────────────────
    # MÉTODO FULLSCREEN
    # ──────────────────────────────
    def open_fullscreen(self):
        """Abrir fullscreen con un clon de la primera cámara"""
        if self.camera_widgets:
            # Le pasamos la primera cámara al Fullscreen (clonada dentro del set_camera)
            self.main_window.fullscreen_view.set_camera(self.camera_widgets[0])
            self.main_window.show_fullscreen()

    # ──────────────────────────────
    # CÁMARAS
    # ──────────────────────────────
    def add_real_camera(self):
        camera = CameraController(0)
        cam_widget = CameraWidget(camera)
        cam_widget.setMinimumSize(400, 300)

        self.cameras.append(camera)
        self.camera_widgets.append(cam_widget)

        self.grid.addWidget(cam_widget, 0, 0)
        self.no_cameras.hide()

        cam_widget.start()

    def start_cameras(self):
        for cam_widget in self.camera_widgets:
            cam_widget.start()

    def stop_cameras(self):
        for cam_widget in self.camera_widgets:
            cam_widget.stop()

    # ──────────────────────────────
    # TOGGLES IA (BOTONES)
    # ──────────────────────────────
    def toggle_detection(self):
        for cam_widget in self.camera_widgets:
            cam_widget.toggle_detection()

    def toggle_trajectory(self):
        for cam_widget in self.camera_widgets:
            cam_widget.toggle_trajectory()

    def toggle_heatmap(self):
        for cam_widget in self.camera_widgets:
            cam_widget.toggle_heatmap()
