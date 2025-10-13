import cv2
import numpy as np
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

canvas = None
draw_color = (0, 0, 255)
brush_thickness = 5

with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7) as hands:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = cv2.flip(frame, 1)
        if canvas is None:
            canvas = np.zeros_like(frame)
        
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                index_finger = hand_landmarks.landmark[8]
                x, y = int(index_finger.x * frame.shape[1]), int(index_finger.y * frame.shape[0])

                cv2.circle(canvas, (x, y), brush_thickness, draw_color, -1)
        combined = cv2.addWeighted(frame, 0.5, canvas, 0.5, 0)
        cv2.imshow("Virtual Painter", combined)

        key = cv2. waitKey(1)
        if key == ord('c'):
            canvas = np.zeros_like(frame)
        elif key == 27:
            break
    cap.release()
    cv2.destroyAllWindows()