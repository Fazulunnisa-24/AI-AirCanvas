import cv2
import numpy as np


class ShapeRecognizer:

    def __init__(self):
        pass

    def recognize(self, points):

        if len(points) < 20:
            return None

        pts = np.array(points, dtype=np.int32)

        x, y, w, h = cv2.boundingRect(pts)

        contour = pts.reshape((-1, 1, 2))

        epsilon = 0.02 * cv2.arcLength(contour, False)

        approx = cv2.approxPolyDP(contour, epsilon, False)

        vertices = len(approx)

        if vertices == 3:
            return "triangle"

        elif vertices == 4:
            return "rectangle"

        elif vertices > 8:
            return "circle"

        else:
            return "line"
        
    def draw_shape(self, canvas, shape, points):

        pts = np.array(points)

        x, y, w, h = cv2.boundingRect(pts)

        if shape == "rectangle":

            cv2.rectangle(
                canvas,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
            )

        elif shape == "circle":

            center = (x + w // 2, y + h // 2)

            radius = max(w, h) // 2

            cv2.circle(
                canvas,
                center,
                radius,
                (255, 0, 0),
                3
            )

        elif shape == "triangle":

            p1 = (x + w // 2, y)
            p2 = (x, y + h)
            p3 = (x + w, y + h)

            triangle = np.array([p1, p2, p3])

            cv2.polylines(
                canvas,
                [triangle],
                True,
                (0, 0, 255),
                3
            )

        elif shape == "line":

            cv2.line(
                canvas,
                tuple(points[0]),
                tuple(points[-1]),
                (255, 255, 0),
                3
            )