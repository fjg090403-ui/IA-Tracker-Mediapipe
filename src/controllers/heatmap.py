import cv2
import numpy as np


class Heatmap:
    def __init__(self, shape):
        self.map = np.zeros(shape[:2], dtype=np.float32)

    def update(self, point):
        if point:
            cv2.circle(self.map, point, 20, 1, -1)

    def draw(self, frame):
        heat = cv2.normalize(self.map, None, 0, 255, cv2.NORM_MINMAX)
        heat = heat.astype("uint8")
        heat = cv2.applyColorMap(heat, cv2.COLORMAP_JET)
        return cv2.addWeighted(frame, 0.7, heat, 0.3, 0)
