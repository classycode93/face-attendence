import cv2
import os
import sys

name = sys.argv[1]
path = f"dataset/{name}"
os.makedirs(path, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0

print("Press SPACE to capture, ESC to exit")

while True:
    ret, frame = cap.read()
    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)
    if key == 32:
        cv2.imwrite(f"{path}/{count}.jpg", frame)
        count += 1
        print("Saved:", count)

    elif key == 27 or count >= 20:
        break

cap.release()
cv2.destroyAllWindows()
