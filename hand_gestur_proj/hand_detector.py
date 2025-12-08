
import mediapipe as mp
import cv2
import numpy as np

class HandDetector:
    def __init__(self, 
                 max_num_hands=2,
                 detection_confidence=0.9,
                 tracking_confidence=0.8):

        self.max_num_hands = max_num_hands

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_num_hands,
            model_complexity=1,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

        self.mp_draw = mp.solutions.drawing_utils

    def process(self, rgb_frame):
        """Send frame to MediaPipe and return results."""
        return self.hands.process(rgb_frame)

    def draw(self, frame, results):
        if results.multi_hand_landmarks:
            for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                label = handedness.classification[0].label  
                score = handedness.classification[0].score

                self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
        return frame