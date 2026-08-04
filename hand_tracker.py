import cv2
import mediapipe as mp
import math


class HandTracker:

    def __init__(self,
                 maxHands=1,
                 detectionCon=0.7,
                 trackCon=0.7):

        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            max_num_hands=self.maxHands,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        self.mpDraw = mp.solutions.drawing_utils

        self.tipIds = [4, 8, 12, 16, 20]

        self.results = None

    # -------------------------------------
    # Detect Hands
    # -------------------------------------
    def findHands(self, img, draw=True):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                if draw:

                    self.mpDraw.draw_landmarks(
                        img,
                        handLms,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return img

    # -------------------------------------
    # Get Landmark Positions
    # -------------------------------------
    def findPosition(self, img, handNo=0):

        lmList = []

        if self.results and self.results.multi_hand_landmarks:

            if handNo < len(self.results.multi_hand_landmarks):

                myHand = self.results.multi_hand_landmarks[handNo]

                h, w, _ = img.shape

                for id, lm in enumerate(myHand.landmark):

                    cx = int(lm.x * w)
                    cy = int(lm.y * h)

                    lmList.append([id, cx, cy])

        return lmList

    # -------------------------------------
    # Detect Fingers Up
    # Returns:
    # [Thumb, Index, Middle, Ring, Pinky]
    # -------------------------------------
    def fingersUp(self, lmList):

        fingers = []

        if len(lmList) == 0:
            return fingers

        # Thumb

        if lmList[self.tipIds[0]][1] > lmList[self.tipIds[0] - 1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other Fingers

        for id in range(1, 5):

            if lmList[self.tipIds[id]][2] < lmList[self.tipIds[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    # -------------------------------------
    # Distance Between Two Landmarks
    # -------------------------------------
    def findDistance(self, p1, p2, lmList):

        x1 = lmList[p1][1]
        y1 = lmList[p1][2]

        x2 = lmList[p2][1]
        y2 = lmList[p2][2]

        length = math.hypot(x2 - x1, y2 - y1)

        return length

    # -------------------------------------
    # Draw Line Between Two Landmarks
    # -------------------------------------
    def drawDistanceLine(self, img, p1, p2, lmList):

        x1 = lmList[p1][1]
        y1 = lmList[p1][2]

        x2 = lmList[p2][1]
        y2 = lmList[p2][2]

        cv2.line(
            img,
            (x1, y1),
            (x2, y2),
            (255, 255, 255),
            2
        )

        cv2.circle(
            img,
            (x1, y1),
            8,
            (0, 255, 255),
            cv2.FILLED
        )

        cv2.circle(
            img,
            (x2, y2),
            8,
            (0, 255, 255),
            cv2.FILLED
        )

        return img