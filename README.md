# ✋ Hand Gesture Control for Volume & Brightness

A real-time computer vision project that uses **hand gestures** to control **system volume and screen brightness** using a webcam.

This project is built with **Python**, **OpenCV**, and **MediaPipe**, and demonstrates Human–Computer Interaction (HCI) concepts.

---

## 🚀 Features

- 🎥 Real-time hand tracking using webcam
- ✋ Multiple hand gesture recognition
- 🔊 Control system volume
- 💡 Control screen brightness
- 🖥️ On-screen HUD (Volume & Brightness bars)
- ⏱️ Action delay to prevent spam
- 🤚 Supports left & right hands

---

## ✋ Supported Gestures

| Gesture Name | Action |
|--------------|--------|
| OPEN HAND | Increase volume |
| FIST | Decrease volume |
| LIKE 👍 | Mute / Unmute |
| PEACE ✌️ | Set volume to 20% |
| FOUR | Set volume to 50% |
| POINTING ☝️ | Set volume to 100% |
| THREE_High | Increase brightness |
| THREE_Low | Decrease brightness |

---

## 🧠 How It Works

1. Webcam captures video frames
2. MediaPipe detects hand landmarks
3. Finger states are analyzed
4. Gesture rules classify the hand pose
5. Actions are triggered (volume / brightness)
6. HUD displays current status on screen
7. press 0 to close Webcams

