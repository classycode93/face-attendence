import cv2
import csv
import os
from datetime import datetime

model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_model.yml")

labels = {}
with open("labels.txt") as f:
    for line in f:
        k, v = line.strip().split(",")
        labels[int(k)] = v

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

os.makedirs("attendance", exist_ok=True)
today = datetime.now().strftime("%Y-%m-%d")
file_path = f"attendance/{today}.csv"

if not os.path.exists(file_path):
    with open(file_path, "w", newline="") as f:
        csv.writer(f).writerow(["Name", "Time"])

marked = set()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        label, _ = model.predict(face)
        name = labels[label]

        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

        if name not in marked:
            with open(file_path, "a", newline="") as f:
                csv.writer(f).writerow([name, datetime.now().strftime("%H:%M:%S")])
            marked.add(name)

    cv2.imshow("Attendance", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
