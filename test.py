import requests
import cv2
import numpy as np

# Phone IP-camera URL: set your own IP here, or set the IP_CAMERA_URL environment variable.
import os
url = os.environ.get("IP_CAMERA_URL", "http://192.168.1.100:8080/shot.jpg")

while True:
    cam = requests.get(url)
    imgNp = np.array(bytearray(cam.content), dtype=np.uint8)
    img = cv2.imdecode(imgNp, -1)
    cv2.imshow("cam", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
