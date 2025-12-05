import cv2
import mediapipe as mp
import argparse
from hand_detector import HandDetector
from utils import normalize_landmarks, distance, angle
from gesture_rules import detect_gesture
from actions import run_action

def main():

    detector = HandDetector(
        max_num_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7
    )

    cap = cv2.VideoCapture(0)
    current_gesture = None
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = detector.process(frame_rgb)

        gesture_name = None
# for hand, handedness in zip(results.multi_hand_landmarks,
#                             results.multi_handedness):

#     label = handedness.classification[0].label
        if results.multi_hand_landmarks:
            for hand, handedness in zip(results.multi_hand_landmarks,results.multi_handedness):
                label = handedness.classification[0].label
                
                frame_h, frame_w, _ = frame.shape
                landmarks = normalize_landmarks(hand, frame_w, frame_h)

                if label == "Right":
                    landmarks = [(frame_w - x, y) for (x, y) in landmarks]

                gesture_name = detect_gesture(landmarks)

                # show gesture name
                if gesture_name:
                    current_gesture = gesture_name
                    break  
            else:
                current_gesture = None
        else:
            current_gesture = None  
        if current_gesture:         
                    cv2.putText(frame, current_gesture, (30, 60),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.5,
                                (0, 255, 0), 3)
                    

        # draw skeleton
        detector.draw(frame, results)

        cv2.imshow("Hand Gesture Detection", frame)

        if gesture_name:
            run_action(gesture_name)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()