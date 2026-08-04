import cv2
import mediapipe as mp
import numpy as np

mpHands = mp.solutions.hands
hands = mpHands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mpDraw = mp.solutions.drawing_utils

canvas = None

drawColor = (255, 0, 255)
brushThickness = 8
eraserThickness = 40

xp, yp = 0, 0

cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)

    if canvas is None:
        canvas = np.zeros_like(img)

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mpDraw.draw_landmarks(
                img,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            lmList = []

            for id, lm in enumerate(handLms.landmark):

                h, w, c = img.shape
                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lmList.append((cx, cy))

            if len(lmList) != 0:

                x1, y1 = lmList[8]
                x2, y2 = lmList[12]

                fingers = []

                tips = [4, 8, 12, 16, 20]

                # Thumb
                if lmList[4][0] > lmList[3][0]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                # Other fingers
                for tip in tips[1:]:
                    if lmList[tip][1] < lmList[tip - 2][1]:
                        fingers.append(1)
                    else:
                        fingers.append(0)

                # Selection Mode
                if fingers[1] and fingers[2]:

                    xp, yp = 0, 0

                    cv2.rectangle(
                        img,
                        (x1, y1 - 25),
                        (x2, y2 + 25),
                        drawColor,
                        cv2.FILLED
                    )

                    if y1 < 60:

                        if x1 < 150:
                            drawColor = (255, 0, 255)

                        elif x1 < 300:
                            drawColor = (255, 0, 0)

                        elif x1 < 450:
                            drawColor = (0, 255, 0)

                        elif x1 < 600:
                            drawColor = (0, 0, 255)

                        else:
                            drawColor = (0, 0, 0)

                # Drawing Mode
                if fingers[1] and not fingers[2]:

                    cv2.circle(img, (x1, y1), 10, drawColor, cv2.FILLED)

                    if xp == 0 and yp == 0:
                        xp, yp = x1, y1

                    thickness = brushThickness

                    if drawColor == (0, 0, 0):
                        thickness = eraserThickness

                    cv2.line(
                        img,
                        (xp, yp),
                        (x1, y1),
                        drawColor,
                        thickness
                    )

                    cv2.line(
                        canvas,
                        (xp, yp),
                        (x1, y1),
                        drawColor,
                        thickness
                    )

                    xp, yp = x1, y1

    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)

    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas)

    # Color Buttons

    cv2.rectangle(img, (0, 0), (150, 60), (255, 0, 255), -1)
    cv2.putText(img, "Purple", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255),2)

    cv2.rectangle(img, (150, 0), (300, 60), (255, 0, 0), -1)
    cv2.putText(img, "Blue", (180, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255),2)

    cv2.rectangle(img, (300, 0), (450, 60), (0, 255, 0), -1)
    cv2.putText(img, "Green", (320, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255),2)

    cv2.rectangle(img, (450, 0), (600, 60), (0, 0, 255), -1)
    cv2.putText(img, "Red", (490, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255),2)

    cv2.rectangle(img, (600, 0), (800, 60), (0, 0, 0), -1)
    cv2.putText(img, "Eraser", (630, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255),2)

    cv2.imshow("AI Air Canvas", img)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite("drawing.png", canvas)
        print("Drawing Saved")

    elif key == ord('c'):
        canvas = np.zeros_like(img)

    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()