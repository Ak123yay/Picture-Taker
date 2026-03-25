import cv2
import time
import os
from datetime import datetime

# ---------- SETTINGS ----------
camera_index = 1         # 0 = default webcam, 1 = external webcam
photo_interval = 3       # seconds between photos
save_folder = "Office"   # folder to save photos
# -------------------------------

# Create the folder if it doesn't exist
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

# Open the webcam
cap = cv2.VideoCapture(camera_index)

# Set resolution (optional)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print(f"Cannot access webcam {camera_index}")
    exit()

print("Press Ctrl+C in the terminal to stop the program")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        # Create filename with date & time
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(save_folder, f"photo_{timestamp}.jpg")

        # Save the photo
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")

        # Wait before taking the next photo
        time.sleep(photo_interval)

except KeyboardInterrupt:
    print("\nProgram stopped by user")

# Release the webcam
cap.release()
cv2.destroyAllWindows()