from collections import deque
import cv2


class Tracker:
    def __init__(self, max_points=50):
        self.points = deque(maxlen=max_points)

    def update(self, point):
        if point:
            self.points.append(point)

    def draw(self, frame):
        for i in range(1, len(self.points)):
            cv2.line(
                frame,
                self.points[i - 1],
                self.points[i],
                (255, 0, 0),
                2
            )
