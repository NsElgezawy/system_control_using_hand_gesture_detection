import numpy as np

def normalize_landmarks(landmarks, frame_w, frame_h):
    """Convert normalized landmarks to pixel coords."""
    points = []
    for lm in landmarks.landmark:
        x, y = int(lm.x * frame_w), int(lm.y * frame_h)
        points.append((x, y))
    return points

def distance(p1, p2):
    """Euclidean distance between 2 points."""
    return np.linalg.norm(np.array(p1) - np.array(p2))

def angle(a, b, c):
    """Angle between 3 points: a-b-c"""
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    return np.degrees(np.arccos(np.clip(cosine, -1.0, 1.0)))