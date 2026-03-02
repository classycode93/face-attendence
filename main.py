import face_recognition
import cv2
import os
import numpy as np
import pandas as pd
from datetime import datetime

KNOWN_FACES_DIR = "dataset"
ATTENDANCE_FILE = "attendance.csv"

known_encodings = []
known_names = []

print("Loading known faces...")

for name in os.listdir(KNOWN_FACES_DIR):
    person_dir = os.path.join(KNOWN_FACES_DIR, name)
    if not os.path.isdir(person_dir):
        continue

    for file in os.listdir(person_dir):
        img_path = os.path.join(person_dir, file)
        image = face_recognition.load_image_file(img_path)
        encodings = face_recognition.face_encodings(image)

        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(name)

print("Starting camera...")

video = cv2.VideoCapture(0)
marked = set()

while True:
    ret, frame = video.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    for face_encoding, face_location in zip(encodings, locations):
        matches = face_recognition.compare_faces(known_encodings, face_encoding)
        name = "Unknown"

        if True in matches:
            index = matches.index(True)
            name = known_names[index]

            if name not in marked:
                marked.add(name)
                time = datetime.now().strftime("%H:%M:%S")
                date = datetime.now().strftime("%Y-%m-%d")

                df = pd.DataFrame([[name, date, time]],
                                  columns=["Name", "Date", "Time"])
                df.to_csv(ATTENDANCE_FILE, mode='a',
                          header=not os.path.exists(ATTENDANCE_FILE),
                          index=False)

        top, right, bottom, left = face_location
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, name, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Attendance System", frame)

    if cv2.waitKey(1) == 27:  # ESC
        break

video.release()
cv2.destroyAllWindows()
