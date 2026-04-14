import cv2
import time

class CameraController:
    def __init__(self, camera_index=1):
        self.camera_index = camera_index
        self.cap = None
        self.open_camera()
        



    for i in range(5):
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"Cámara funcionando en índice {i}")
            cap.release()


    def open_camera(self):
        """Abre la cámara usando DirectShow y resolución estándar"""
        if self.cap is None or not self.cap.isOpened():
            print(f"CameraController: opening camera {self.camera_index}")
            self.cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

            # 🔹 Ajustar resolución
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

            time.sleep(0.5)  # estabiliza la cámara

            if not self.cap.isOpened():
                raise RuntimeError(f"No se pudo abrir la cámara {self.camera_index}")


    def read_frame(self):
        """Devuelve el frame actual de la cámara o None si falla"""
        if self.cap is None or not self.cap.isOpened():
            self.open_camera()  # intenta reabrir si se cerró
            return None
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        """Cierra la cámara"""
        if self.cap is not None and self.cap.isOpened():
            self.cap.release()
            self.cap = None
            print(f"CameraController: released camera {self.camera_index}")
