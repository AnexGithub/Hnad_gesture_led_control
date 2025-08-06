import cv2
import mediapipe as mp
import serial
import time

# Connect to Arduino serial (adjust COM port or /dev/ttyUSBx accordingly)
arduino = serial.Serial('COM20', 9600)  # Replace 'COM3' with your port
time.sleep(2)  # Wait for Arduino to initialize

# MediaPipe hand model
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

prev_command = ""

cap = cv2.VideoCapture(0)

def get_finger_state(hand_landmarks):
    """Returns True if hand is open, False if closed (fist)."""
    finger_tip_ids = [8, 12, 16, 20]  # Index to pinky
    open_fingers = 0
    for tip_id in finger_tip_ids:
        if hand_landmarks.landmark[tip_id].y < hand_landmarks.landmark[tip_id - 2].y:
            open_fingers += 1
    return open_fingers >= 3

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip and convert to RGB
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_landmark in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmark, mp_hands.HAND_CONNECTIONS)
            is_open = get_finger_state(hand_landmark)
            command = "ON" if is_open else "OFF"

            if command != prev_command:
                arduino.write((command + '\n').encode())
                print(f"Sent command: {command}")
                prev_command = command

    cv2.imshow("Gesture Control", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC key to quit
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
