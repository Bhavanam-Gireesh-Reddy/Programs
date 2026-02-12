# control_sender.py
import cv2
import mediapipe as mp
import pyautogui
import math
import socket
import pyperclip
import time

# --- Configuration ---
RECEIVER_IP = "192.168.31.253"  # <--- IMPORTANT: CHANGE THIS to the receiver's IP
RECEIVER_PORT = 65432

# --- Setup ---
pyautogui.FAILSAFE = False  # Disables the fail-safe feature
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7, max_num_hands=1)
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0) # Use camera 0

# Get screen dimensions
screen_width, screen_height = pyautogui.size()

# State management variables
is_clicking = False
last_send_time = 0
send_cooldown = 3 # Cooldown in seconds to prevent spamming

def send_clipboard_data():
    """Connects to the receiver and sends the current clipboard content."""
    global last_send_time
    current_time = time.time()
    
    # Check if cooldown period has passed
    if current_time - last_send_time < send_cooldown:
        print("Send command on cooldown.")
        return False
        
    try:
        # Get data from clipboard
        data_to_send = pyperclip.paste()
        if not data_to_send:
            print("Clipboard is empty. Nothing to send.")
            return False

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((RECEIVER_IP, RECEIVER_PORT))
            s.sendall(data_to_send.encode('utf-8'))
            print(f"🚀 Data sent successfully to {RECEIVER_IP}!")
            last_send_time = current_time # Update the last send time
            return True

    except Exception as e:
        print(f"Error sending data: {e}")
        return False

def main():
    global is_clicking
    
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            break

        # Flip the image horizontally for a mirror-like effect
        image = cv2.flip(image, 1)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)
        
        display_text = ""

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0] # Use the first detected hand
            
            # Draw landmarks for visualization
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # --- Get key landmark coordinates ---
            # Index finger tip (landmark 8)
            index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            # Thumb tip (landmark 4)
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            # Middle finger tip (landmark 12)
            middle_tip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
            
            # Convert normalized coordinates to pixel coordinates
            h, w, _ = image.shape
            index_x, index_y = int(index_tip.x * w), int(index_tip.y * h)
            thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
            middle_x, middle_y = int(middle_tip.x * w), int(middle_tip.y * h)
            
            # --- 1. Mouse Movement ---
            # Map hand position to screen position
            screen_x = int(screen_width * index_tip.x)
            screen_y = int(screen_height * index_tip.y)
            pyautogui.moveTo(screen_x, screen_y, duration=0.1)
            
            # --- 2. Left Click Gesture ---
            # Calculate distance between index and thumb tips
            click_distance = math.hypot(index_x - thumb_x, index_y - thumb_y)
            if click_distance < 30: # Threshold for click
                if not is_clicking:
                    pyautogui.click()
                    display_text = "CLICK!"
                    is_clicking = True # Prevent multiple clicks
            else:
                is_clicking = False
            
            # --- 3. Send Data Gesture ---
            # Calculate distance between middle and thumb tips
            send_distance = math.hypot(middle_x - thumb_x, middle_y - thumb_y)
            if send_distance < 30: # Threshold for send
                if send_clipboard_data():
                    display_text = "SENDING DATA!"

        # Display status text on the screen
        if display_text:
            cv2.putText(image, display_text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                        1, (0, 255, 0), 2, cv2.LINE_AA)

        cv2.imshow('Hand Gesture Control', image)
        
        # Press 'q' to quit
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    hands.close()

if __name__ == '__main__':
    main()