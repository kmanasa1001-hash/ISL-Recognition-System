import cv2
import numpy as np
import mediapipe as mp

FRAMES = 30
FEATURES = 126

def frame_to_features(frame, hands):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)
    values = []
    for hand_name in ("left_hand_landmarks", "right_hand_landmarks"):
        hand = getattr(result, hand_name)
        if hand:
            for lm in hand.landmark:
                values.extend([lm.x, lm.y, lm.z])
        else:
            values.extend([0.0] * 63)
    return np.asarray(values, dtype=np.float32)

def video_to_sequence(path, frame_count=FRAMES):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise ValueError("Unable to open uploaded video")
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or frame_count
    indices = np.linspace(0, max(total - 1, 0), frame_count).astype(int)
    output = []
    with mp.solutions.hands.Hands(
        static_image_mode=False, max_num_hands=2,
        min_detection_confidence=0.5, min_tracking_confidence=0.5
    ) as hands:
        current = 0
        target_i = 0
        ok, frame = cap.read()
        while ok and target_i < frame_count:
            if current == indices[target_i]:
                output.append(frame_to_features(frame, hands))
                target_i += 1
            current += 1
            ok, frame = cap.read()
    cap.release()
    if not output:
        raise ValueError("No frames found in video")
    while len(output) < frame_count:
        output.append(output[-1])
    return np.stack(output[:frame_count])
