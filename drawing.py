import cv2
import numpy as np
import os
from datetime import datetime


class DrawingBoard:

    def __init__(self):

        self.canvas = None

        self.previous_x = 0
        self.previous_y = 0

        self.brush_thickness = 10
        self.eraser_thickness = 40

        # Undo History
        self.history = []
        self.max_history = 20
        self.points = []

    # ------------------------------------
    # Create Canvas
    # ------------------------------------
    def create_canvas(self, img):

        if self.canvas is None:
            self.canvas = np.zeros_like(img)

    # ------------------------------------
    # Save Canvas State (Undo)
    # ------------------------------------
    def save_state(self):

        if self.canvas is not None:

            self.history.append(self.canvas.copy())

            if len(self.history) > self.max_history:
                self.history.pop(0)

    # ------------------------------------
    # Draw
    # ------------------------------------
    def draw(self, img, x, y, color):

        if self.previous_x == 0 and self.previous_y == 0:

            self.save_state()

            self.previous_x = x
            self.previous_y = y
            self.points.append((x, y))

        thickness = self.brush_thickness

        if color == (0, 0, 0):
            thickness = self.eraser_thickness

        cv2.line(
            self.canvas,
            (self.previous_x, self.previous_y),
            (x, y),
            color,
            thickness
        )

        self.previous_x = x
        self.previous_y = y

    # ------------------------------------
    # Reset Previous Position
    # ------------------------------------
    def reset(self):

        self.previous_x = 0
        self.previous_y = 0

    # ------------------------------------
    # Merge Canvas with Webcam
    # ------------------------------------
    def merge(self, img):

        gray = cv2.cvtColor(
            self.canvas,
            cv2.COLOR_BGR2GRAY
        )

        _, inv = cv2.threshold(
            gray,
            50,
            255,
            cv2.THRESH_BINARY_INV
        )

        inv = cv2.cvtColor(
            inv,
            cv2.COLOR_GRAY2BGR
        )

        img = cv2.bitwise_and(img, inv)

        img = cv2.bitwise_or(img, self.canvas)

        return img

    # ------------------------------------
    # Clear Canvas
    # ------------------------------------
    def clear(self):

        if self.canvas is not None:
            self.canvas[:] = 0

        self.reset()

    # ------------------------------------
    # Undo
    # ------------------------------------
    def undo(self):

        if len(self.history) > 0:

            self.canvas = self.history.pop()

    # ------------------------------------
    # Save Drawing
    # ------------------------------------
    def save(self):

        if self.canvas is None:
            return

        os.makedirs("drawings", exist_ok=True)

        filename = datetime.now().strftime(
            "drawings/drawing_%Y%m%d_%H%M%S.png"
        )

        cv2.imwrite(filename, self.canvas)

        print(f"Saved: {filename}")

    # ------------------------------------
    # Brush Size
    # ------------------------------------
    def set_brush_size(self, size):

        size = int(size)

        if size < 5:
            size = 5

        if size > 50:
            size = 50

        self.brush_thickness = size

    # ------------------------------------
    # Brush Size Display
    # ------------------------------------
    def draw_brush_size(self, img):

        cv2.rectangle(
            img,
            (920, 10),
            (1270, 60),
            (45, 45, 45),
            -1
        )

        cv2.putText(
            img,
            f"Brush Size : {self.brush_thickness}px",
            (940, 42),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    # ------------------------------------
    # Current Tool Display
    # ------------------------------------
    def draw_tool_name(self, img, color):

        tool = "Brush"

        if color == (0, 0, 0):
            tool = "Eraser"

        cv2.putText(
            img,
            f"Tool : {tool}",
            (940, 95),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # ------------------------------------
    # Draw FPS
    # ------------------------------------
    def draw_fps(self, img, fps):

        cv2.putText(
            img,
            f"FPS : {int(fps)}",
            (940, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )
    def get_points(self):
        return self.points
    
    def clear_points(self):
        self.points = []