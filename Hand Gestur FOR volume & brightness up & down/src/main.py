import cv2
import mediapipe as mp
import argparse
from hand_detector import HandDetector
from utils import normalize_landmarks, distance, angle
from gesture_rules import detect_gesture
from actions import run_action
from pycaw.pycaw import AudioUtilities
import screen_brightness_control as sbc
import time


# ---------------- Audio Init ----------------
devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume

# ---------------- HUD ----------------
def draw_hud(frame, gesture):
    vol = int(volume.GetMasterVolumeLevelScalar() * 100)
    bright = sbc.get_brightness()[0]

    cv2.rectangle(frame, (20, 20), (360, 160), (0, 0, 0), -1)

    if gesture:
        cv2.putText(frame, f"Gesture: {gesture}", (30, 55),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, "Volume", (30, 85),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.rectangle(frame, (110, 70), (110 + vol * 2, 90), (0, 255, 0), -1)

    cv2.putText(frame, "Brightness", (30, 125),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.rectangle(frame, (110, 110), (110 + bright * 2, 130), (255, 255, 0), -1)


def main():
    
    detector = HandDetector(
        max_num_hands=2,
        detection_confidence=0.9,
        tracking_confidence=0.8
    )

    cap = cv2.VideoCapture(0)
    current_gesture = None

    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)
        if not ret:
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = detector.process(frame_rgb)

        gesture_name = None

        if results.multi_hand_landmarks:
            for hand, handedness in zip(results.multi_hand_landmarks,
                                        results.multi_handedness):

                label = handedness.classification[0].label

                frame_h, frame_w, _ = frame.shape
                landmarks = normalize_landmarks(hand, frame_w, frame_h)

                # Flip right hand first
                if label == "Right":
                    landmarks = [(frame_w - x, y) for (x, y) in landmarks]

                # Detect gesture
                gesture_name = detect_gesture(landmarks)

                if gesture_name:
                    current_gesture = gesture_name
                    break
            else:
                current_gesture = None
        else:
            current_gesture = None

        # Draw skeleton
        detector.draw(frame, results)

        # Draw HUD
        draw_hud(frame, current_gesture)

        cv2.imshow("Hand Gesture Detection", frame)

        if gesture_name:
            run_action(gesture_name)

        if cv2.waitKey(1) & 0xFF == ord('0'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
