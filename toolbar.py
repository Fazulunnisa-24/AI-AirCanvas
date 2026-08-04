import cv2

# ==========================
# Colors (BGR)
# ==========================

PURPLE = (255, 0, 255)
BLUE = (255, 0, 0)
GREEN = (0, 255, 0)
RED = (0, 0, 255)
YELLOW = (0, 255, 255)
BLACK = (0, 0, 0)

WHITE = (255, 255, 255)
GRAY = (45, 45, 45)
LIGHT_GRAY = (220, 220, 220)

# ==========================
# Color Palette
# ==========================

COLORS = [
    PURPLE,
    BLUE,
    GREEN,
    RED,
    YELLOW,
    BLACK
]

COLOR_POSITIONS = [120, 190, 260, 330, 400, 470]

# ==========================
# Toolbar Buttons
# ==========================

BUTTONS = {
    "SAVE": (650, 20, 120, 40),
    "CLEAR": (790, 20, 120, 40),
    "UNDO": (930, 20, 120, 40)
}


# ==========================
# Draw Toolbar
# ==========================

def draw_toolbar(img, selected_color):

    h, w = img.shape[:2]

    cv2.rectangle(img, (0, 0), (w, 80), GRAY, -1)

    # Draw Colors
    for i, color in enumerate(COLORS):

        x = COLOR_POSITIONS[i]

        cv2.circle(
            img,
            (x, 40),
            20,
            color,
            -1
        )

        if color == selected_color:

            cv2.circle(
                img,
                (x, 40),
                25,
                WHITE,
                3
            )

    # Draw Buttons
    for name, (bx, by, bw, bh) in BUTTONS.items():

        cv2.rectangle(
            img,
            (bx, by),
            (bx + bw, by + bh),
            (80, 80, 80),
            -1
        )

        cv2.rectangle(
            img,
            (bx, by),
            (bx + bw, by + bh),
            WHITE,
            2
        )

        cv2.putText(
            img,
            name,
            (bx + 18, by + 28),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            WHITE,
            2
        )

    # Project Title
    cv2.putText(
        img,
        "AI AIR CANVAS",
        (1080, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        WHITE,
        2
    )

    return img


# ==========================
# Brush Slider
# ==========================

def draw_brush_slider(img, brush_size):

    slider_left = 20
    slider_right = 80

    top = 120
    bottom = 500

    # Panel
    cv2.rectangle(
        img,
        (slider_left, 80),
        (slider_right, 540),
        LIGHT_GRAY,
        -1
    )

    cv2.rectangle(
        img,
        (slider_left, 80),
        (slider_right, 540),
        GRAY,
        2
    )

    # Brush Label
    cv2.putText(
        img,
        "B",
        (42, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        BLACK,
        2
    )

    # Slider Line
    cv2.line(
        img,
        (50, top),
        (50, bottom),
        (180, 180, 180),
        6
    )

    # Brush Position
    slider_y = int(
        bottom - ((brush_size - 5) / 45) * (bottom - top)
    )

    cv2.circle(
        img,
        (50, slider_y),
        12,
        BLUE,
        -1
    )

    cv2.putText(
        img,
        str(brush_size),
        (30, 530),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        BLACK,
        2
    )

    return img


# ==========================
# Slider Value
# ==========================

def slider_value(x, y):

    top = 120
    bottom = 500

    if 20 <= x <= 80 and top <= y <= bottom:

        value = int(
            5 + ((bottom - y) / (bottom - top)) * 45
        )

        if value < 5:
            value = 5

        if value > 50:
            value = 50

        return value

    return None


# ==========================
# Detect Color
# ==========================

def get_selected_color(x, y):

    if y > 80:
        return None

    for i, cx in enumerate(COLOR_POSITIONS):

        if abs(x - cx) <= 25:
            return COLORS[i]

    return None


# ==========================
# Detect Buttons
# ==========================

def get_button(x, y):

    for name, (bx, by, bw, bh) in BUTTONS.items():

        if bx <= x <= bx + bw and by <= y <= by + bh:

            return name

    return None