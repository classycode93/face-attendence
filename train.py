import cv2
import os
import numpy as np

data_dir = "dataset"
faces = []
labels = []
label_map = {}
current_label = 0

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

for person in os.listdir(data_dir):
    label_map[current_label] = person
    person_path = os.path.join(data_dir, person)

    for img in os.listdir(person_path):
        img_path = os.path.join(person_path, img)
        gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        detected = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in detected:
            faces.append(gray[y:y+h, x:x+w])
            labels.append(current_label)

    current_label += 1

model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, np.array(labels))
model.save("face_model.yml")

with open("labels.txt", "w") as f:
    for k, v in label_map.items():
        f.write(f"{k},{v}\n")

print("Training completed")
