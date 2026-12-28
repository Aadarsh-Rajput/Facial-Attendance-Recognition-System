<div align="center">

<img src="./banner.svg" width="100%" alt="Facial Attendance System" />

<br />

<img src="https://img.shields.io/badge/Python-0e75b6?style=for-the-badge" alt="Python" /> <img src="https://img.shields.io/badge/OpenCV-0e75b6?style=for-the-badge" alt="OpenCV" /> <img src="https://img.shields.io/badge/Computer%20Vision-0e75b6?style=for-the-badge" alt="Computer Vision" /> <img src="https://img.shields.io/badge/Tkinter-0e75b6?style=for-the-badge" alt="Tkinter" />
<img src="https://img.shields.io/badge/License-MIT-e8830c?style=for-the-badge" alt="MIT License" />

</div>

An intelligent attendance management system that uses computer vision and face recognition to automatically mark student attendance. It removes manual attendance work and records attendance quickly and accurately in classrooms.

## 📌 Overview

Traditional attendance systems are time-consuming and prone to human error. This project automates the full flow:

1. Register a student and capture face images
2. Train the face recognition model
3. Recognise students in real time through a webcam
4. Record attendance automatically, subject-wise, in CSV files

## ✨ Features

- Student registration using face images
- Face detection using Haar Cascade classifier
- Face recognition using the LBPH algorithm
- Automatic attendance marking through webcam
- Manual attendance entry option
- Attendance report viewing, subject-wise records
- User-friendly Tkinter GUI with text-to-speech prompts
- CSV-based data storage

## 🛠️ Technologies Used

- **Language:** Python
- **Computer Vision:** OpenCV, Haar Cascade, LBPH Face Recognizer
- **GUI:** Tkinter
- **Data:** NumPy, Pandas, Pillow, pyttsx3

## 📂 Project Structure

```text
Facial-Attendance-Recognition-System/
├── attendance.py            # Main GUI application
├── automaticAttedance.py    # Automatic attendance marking
├── takeImage.py             # Capture student face images
├── trainImage.py            # Train the recognition model
├── show_attendance.py       # View attendance reports
├── takemanually.py          # Manual attendance entry
├── haarcascade_frontalface_default.xml
├── haarcascade_frontalface_alt.xml
├── requirements.txt
└── README.md
```

## ▶️ How to Run

```bash
git clone https://github.com/Aadarsh-Rajput/Facial-Attendance-Recognition-System.git
cd Facial-Attendance-Recognition-System
pip install -r requirements.txt
python attendance.py
```

A webcam is required for face capture and automatic attendance.

## 👨‍💻 Author

**Aadarsh Rajput** — [GitHub](https://github.com/Aadarsh-Rajput) · [LinkedIn](https://www.linkedin.com/in/aadarsh-rajput-00701a368)
