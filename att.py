import cv2
import numpy as np
import os
import pandas as pd
from datetime import datetime
from deepface import DeepFace
import time

# Create ImagesAttendance to hold images
path = 'ImagesAttendance'
if not os.path.exists(path):
    os.makedirs(path)
    print(f"Created {path} folder. Add one photo per person (name.jpg)")

# Load the faces to remember
known_faces = {}
print("Loading training images...")
for filename in os.listdir(path):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        name = os.path.splitext(filename)[0]
        img_path = os.path.join(path, filename)
        known_faces[name] = img_path
        print(f"Loaded: {name}")

if not known_faces:
    print("ERROR: No images in ImagesAttendance/. Add photos first!")
    exit()

print(f"Loaded {len(known_faces)} people. Starting webcam...")

# Attendance CSV
ATTENDANCE_FILE = 'Attendance.csv'

def mark_attendance(name):
    try:
        # Initialize CSV if doesn't exist
        if not os.path.exists(ATTENDANCE_FILE):
            df_new = pd.DataFrame(columns=['Name', 'Time'])
            df_new.to_csv(ATTENDANCE_FILE, index=False)
        
        # Check if already marked THIS HOUR (for testing)
        df = pd.read_csv(ATTENDANCE_FILE)
        current_hour = datetime.now().strftime('%Y-%m-%d %H')
        recent_hour = df[df['Time'].str.contains(current_hour, na=False, regex=False)]['Name'].str.strip()
        
        if name not in recent_hour.values:
            now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            # Fast append without full rewrite
            with open(ATTENDANCE_FILE, 'a', newline='', encoding='utf-8') as f:
                pd.DataFrame({'Name': [name], 'Time': [now]}).to_csv(f, 
                    index=False, header=False, mode='a')
            print(f"✅ ATTENDANCE: {name} at {now}")
        else:
            print(f"ℹ️ {name} already marked this hour ({current_hour})")
            
    except Exception as e:
        print(f"CSV error (safe to ignore): {e}")

# Webcam setup with consistent resolution
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

frame_count = 0
last_detection = {}

print("🎥 Stand in good light, face front. Green box = recognized!")
print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    
    # Mirror effect
    frame = cv2.flip(frame, 1)
    
    # Process every 3rd frame (CPU friendly)
    if frame_count % 3 == 0:
        match_found = False
        for name, img_path in known_faces.items():
            try:
                # Skip if spamming (1 min cooldown per person)
                current_time = time.time()
                if name in last_detection and current_time - last_detection[name] < 60:
                    continue
                
                # DeepFace verification
                result = DeepFace.verify(frame, img_path, enforce_detection=False, 
                                       model_name='VGG-Face', distance_metric='cosine')
                
                if result['verified'] and result['distance'] < 0.50:
                    mark_attendance(name)
                    last_detection[name] = current_time
                    
                    # Visual feedback: Green box + confidence
                    h, w = frame.shape[:2]
                    cv2.rectangle(frame, (50, 50), (w-50, h-50), (0, 255, 0), 3)
                    confidence = max(0, (1 - result['distance']) * 100)
                    cv2.putText(frame, f"{name} ({confidence:.1f}%)", (60, 90), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                    match_found = True
                    break  # First match wins
                
            except:
                continue  # Silent fail: bad angle, lighting, etc.
        
        if not match_found:
            cv2.putText(frame, "No match - Get closer & face camera", 
                       (10, frame.shape[0]-20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    
    frame_count += 1
    
    # Live stats
    fps = frame_count / max(1, time.time())
    cv2.putText(frame, f"FPS: {fps:.1f} | Frames: {frame_count}", 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    cv2.imshow('Smart Attendance System - Per Hour Mode', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Session complete. Check Attendance.csv")
print(f"📊 Total frames processed: {frame_count}")