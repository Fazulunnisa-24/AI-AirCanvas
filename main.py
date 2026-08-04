import cv2
import time

from hand_tracker import HandTracker
from drawing import DrawingBoard
from shape_recognition import ShapeRecognizer
from toolbar import (
    draw_toolbar,
    draw_brush_slider,
    get_selected_color,
    slider_value,
    get_button
)
shape_ai = ShapeRecognizer()
# ====================================
# Camera
# ====================================

cap = cv2.VideoCapture(0)

cap.set(3, 1280)
cap.set(4, 720)

tracker = HandTracker()

board = DrawingBoard()

selected_color = (255, 0, 255)

prev_time = 0

# ====================================
# Main Loop
# ====================================

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    board.create_canvas(img)

    img = tracker.findHands(img)

    lmList = tracker.findPosition(img)

    if len(lmList) != 0:

        fingers = tracker.fingersUp(lmList)

        x = lmList[8][1]
        y = lmList[8][2]

        # -----------------------------------
        # Brush Slider
        # -----------------------------------

        size = slider_value(x, y)

        if size is not None:

            board.set_brush_size(size)

            board.reset()

        # -----------------------------------
        # Toolbar Buttons
        # -----------------------------------

        button = get_button(x, y)

        if button == "SAVE":

            board.save()

            time.sleep(0.3)

        elif button == "CLEAR":

            board.clear()

            time.sleep(0.3)

        elif button == "UNDO":

            board.undo()

            time.sleep(0.3)

        # -----------------------------------
        # Color Selection
        # -----------------------------------

        color = get_selected_color(x, y)

        if color is not None:

            selected_color = color

            board.reset()
        # -----------------------------------
        # Drawing Mode
        # Index Finger Only
        # -----------------------------------

        if len(fingers) == 5:

            # Index Finger Up
            if fingers[1] == 1 and fingers[2] == 0:

                board.draw(
                    img,
                    x,
                    y,
                    selected_color
                )

                cv2.circle(
                    img,
                    (x, y),
                    10,
                    selected_color,
                    cv2.FILLED
                )

            # Selection Mode
            elif fingers[1] == 1 and fingers[2] == 1:

                board.reset()

            else:

                board.reset()

    else:

        points = board.get_points()

        if len(points) > 20:

            shape = shape_ai.recognize(points)

            if shape is not None:

                board.clear()

                shape_ai.draw_shape(
                    board.canvas,
                    shape,
                    points
                )

            board.clear_points()

        board.reset()

    # -----------------------------------
    # Merge Canvas
    # -----------------------------------

    img = board.merge(img)

    # -----------------------------------
    # Toolbar
    # -----------------------------------

    img = draw_toolbar(
        img,
        selected_color
    )

    img = draw_brush_slider(
        img,
        board.brush_thickness
    )

    # -----------------------------------
    # Brush Size
    # -----------------------------------

    board.draw_brush_size(img)

    board.draw_tool_name(
        img,
        selected_color
    )

    # -----------------------------------
    # FPS
    # -----------------------------------

    current_time = time.time()

    fps = 1 / (current_time - prev_time) if prev_time != 0 else 0

    prev_time = current_time

    board.draw_fps(
        img,
        fps
    )

    # -----------------------------------
    # Instructions
    # -----------------------------------

    cv2.putText(
        img,
        "Index Finger = Draw",
        (100, 650),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255,255,255),
        2
    )

    cv2.putText(
        img,
        "Index + Middle = Select",
        (380,650),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255,255,255),
        2
    )

    cv2.putText(
        img,
        "Move finger on left slider to change brush size",
        (720,650),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0,255,255),
        2
    )

    # -----------------------------------
    # Show Window
    # -----------------------------------

    cv2.imshow(
        "AI Air Canvas",
        img
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):

        board.save()

    elif key == ord("c"):

        board.clear()

    elif key == ord("u"):

        board.undo()

    elif key == 27:

        break

# ====================================
# Cleanup
# ====================================

cap.release()

cv2.destroyAllWindows()