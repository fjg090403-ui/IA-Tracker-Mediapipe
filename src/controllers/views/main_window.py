from PySide6.QtWidgets import QMainWindow, QStackedWidget
from views.general_view import GeneralView
from views.detail_view import DetailView
from views.fullscreen_view import FullscreenView

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Cámaras")
        self.resize(1200, 800)

        self.stack = QStackedWidget()

        self.general_view = GeneralView(self)
        self.detail_view = DetailView(self)
        self.fullscreen_view = FullscreenView(self)

        self.stack.addWidget(self.general_view)
        self.stack.addWidget(self.detail_view)
        self.stack.addWidget(self.fullscreen_view)

        self.setCentralWidget(self.stack)

    # Métodos para cambiar de vista
    def show_general(self):
        self.stack.setCurrentWidget(self.general_view)

    def show_detail(self):
        self.stack.setCurrentWidget(self.detail_view)

    def show_fullscreen(self):
        self.stack.setCurrentWidget(self.fullscreen_view)
