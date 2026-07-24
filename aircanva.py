import cv2
import numpy as np
import mediapipe as mp
import os
import time

# --- INITIALIZATION ---
mp_hands = mp.solutions.hands # type: ignore
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.5, max_num_hands=1)
mp_draw = mp.solutions.drawing_utils # type: ignore

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

canvas_img = np.zeros((720, 1280, 3), np.uint8)

draw_color = (255, 0, 0)  # Default Blue (BGR)
brush_thickness = 15
eraser_thickness = 50
prev_x, prev_y = 0, 0
prev_time = 0

SAVE_FOLDER = "air_canvas_saves"
os.makedirs(SAVE_FOLDER, exist_ok=True)


def draw_header(frame, curr_color, thickness):
    cv2.rectangle(frame, (40, 1), (140, 65), (0, 0, 0), -1)      # Clear
    cv2.rectangle(frame, (160, 1), (255, 65), (255, 0, 0), -1)   # Blue
    cv2.rectangle(frame, (275, 1), (370, 65), (0, 255, 0), -1)   # Green
    cv2.rectangle(frame, (390, 1), (485, 65), (0, 0, 255), -1)   # Red
    cv2.rectangle(frame, (505, 1), (600, 65), (0, 255, 255), -1) # Yellow

    cv2.putText(frame, "CLEAR", (49, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, "BLUE", (185, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, "GREEN", (295, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, "RED", (420, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, "YELLOW", (515, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 2, cv2.LINE_AA)

    cv2.circle(frame, (1200, 33), 25, curr_color, -1)
    cv2.putText(frame, f"Thickness: {thickness}", (900, 33), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)
    return frame


while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    try:
        result = hands.process(rgb_frame)
        landmarks = result.multi_hand_landmarks
    except Exception as e:
        print("MediaPipe hands.process error:", e)
        landmarks = None

    if landmarks:
        my_hand = landmarks[0]

        x1, y1 = int(my_hand.landmark[8].x * 1280), int(my_hand.landmark[8].y * 720)
        x2, y2 = int(my_hand.landmark[12].x * 1280), int(my_hand.landmark[12].y * 720)

        index_up = my_hand.landmark[8].y < my_hand.landmark[6].y
        middle_up = my_hand.landmark[12].y < my_hand.landmark[10].y

        # --- SELECTION MODE (Two Fingers Up) ---
        if index_up and middle_up:
            prev_x, prev_y = 0, 0  # reset so line doesn't jump when drawing resumes

            if y1 < 65:
                if 40 < x1 < 140:
                    canvas_img = np.zeros((720, 1280, 3), np.uint8)
                elif 160 < x1 < 255:
                    draw_color = (255, 0, 0)
                elif 275 < x1 < 370:
                    draw_color = (0, 255, 0)
                elif 390 < x1 < 485:
                    draw_color = (0, 0, 255)
                elif 505 < x1 < 600:
                    draw_color = (0, 255, 255)

            cv2.rectangle(frame, (x1 - 25, y1 - 25), (x2 + 25, y2 + 25), draw_color, -1)

        # --- DRAWING MODE (Only Index Finger Up) ---
        elif index_up:
            cv2.circle(frame, (x1, y1), 15, draw_color, cv2.FILLED)

            if prev_x == 0 and prev_y == 0:
                prev_x, prev_y = x1, y1

            # smoothing: blend new point with previous to reduce jitter
            x1 = int(prev_x + (x1 - prev_x) * 0.6)
            y1 = int(prev_y + (y1 - prev_y) * 0.6)

            cv2.line(frame, (prev_x, prev_y), (x1, y1), draw_color, brush_thickness)
            cv2.line(canvas_img, (prev_x, prev_y), (x1, y1), draw_color, brush_thickness)

            prev_x, prev_y = x1, y1
        else:
            prev_x, prev_y = 0, 0
    else:
        prev_x, prev_y = 0, 0

    frame = draw_header(frame, draw_color, brush_thickness)

    # Merge canvas with live feed (transparent background trick)
    img_gray = cv2.cvtColor(canvas_img, cv2.COLOR_BGR2GRAY)
    _, img_inv = cv2.threshold(img_gray, 50, 255, cv2.THRESH_BINARY_INV)
    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, img_inv)
    frame = cv2.bitwise_or(frame, canvas_img)

    # FPS counter
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time else 0
    prev_time = curr_time
    cv2.putText(frame, f"FPS: {int(fps)}", (1100, 700), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Abeer's Air Canvas", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        filename = os.path.join(SAVE_FOLDER, f"drawing_{int(time.time())}.png")
        cv2.imwrite(filename, canvas_img)
        print(f"Saved: {filename}")
    elif key == ord('+'):
        brush_thickness = min(brush_thickness + 5, 60)
    elif key == ord('-'):
        brush_thickness = max(brush_thickness - 5, 5)

cap.release()
cv2.destroyAllWindows()