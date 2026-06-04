# 🎓 Face Recognition Based Attendance Management System

An intelligent attendance management system that uses Computer Vision and Facial Recognition to automatically mark student attendance. The system eliminates manual attendance processes and provides a fast, accurate, and secure way to record attendance in classrooms.

---

## 📌 Project Overview

Traditional attendance systems are time-consuming and prone to human error. This project automates attendance recording using face recognition technology.

The system captures student images, trains a facial recognition model, identifies students in real time through a webcam, and records attendance automatically.

---

## ✨ Features

* Student Registration using Face Images
* Face Detection using Haar Cascade Classifier
* Face Recognition using LBPH Algorithm
* Automatic Attendance Marking
* Manual Attendance Entry Option
* Attendance Report Generation
* Subject-wise Attendance Records
* User-Friendly GUI using Tkinter
* CSV-based Data Storage

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Computer Vision

* OpenCV
* Haar Cascade Classifier
* LBPH Face Recognizer

### GUI

* Tkinter

### Data Processing

* NumPy
* Pandas

### Additional Libraries

* Pillow
* pyttsx3 (Text-to-Speech)

---

## 📂 Project Structure

```text
FaceRecognitionAttendanceSystem/
│
├── attendance.py
├── automaticAttedance.py
├── takeImage.py
├── trainImage.py
├── show_attendance.py
├── takemanually.py
├── test.py
│
├── TrainingImage/
├── TrainingImageLabel/
├── Attendance/
├── StudentDetails/
│
├── haarcascade_frontalface_default.xml
├── haarcascade_frontalface_alt.xml
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Working Procedure

### Step 1: Register Student

* Enter Enrollment Number
* Enter Student Name
* Capture Face Images
* Store Images for Training

### Step 2: Train Model

* Extract facial features
* Train LBPH Face Recognition Model
* Save trained model file

### Step 3: Automatic Attendance

* Start webcam
* Detect faces
* Recognize registered students
* Mark attendance automatically

### Step 4: Generate Attendance Reports

* Attendance stored in CSV format
* Subject-wise attendance tracking
* Attendance percentage calculation

---

## 🧠 Face Recognition Workflow

```text
Student Registration
        │
        ▼
Face Image Capture
        │
        ▼
Dataset Creation
        │
        ▼
LBPH Model Training
        │
        ▼
Real-Time Face Recognition
        │
        ▼
Automatic Attendance Marking
        │
        ▼
Attendance Report Generation
```

---

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/FacialAttendanceSystem.git
cd FacialAttendanceSystem
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python attendance.py
```

---

## 📋 Dependencies

* NumPy
* OpenCV
* OpenCV-Contrib
* Pandas
* Pillow
* OpenPyXL
* pyttsx3

---

## 🎯 Applications

* Colleges
* Schools
* Coaching Institutes
* Training Centers
* Corporate Employee Attendance Systems

---

## 🚀 Future Enhancements

* Cloud Database Integration
* Mobile Application Support
* Multi-Camera Attendance System
* Email Notifications
* Attendance Analytics Dashboard
* Face Mask Detection Support

---

## 👨‍💻 Author

**Amos Gaikwad, Shreyash Bhagat, Aadarsh Rajput, Praj Tarapurkar**

B.Tech Computer Science Engineering

MIT ADT University

---

## 📜 License

This project is intended for educational and research purposes.

Feel free to use, modify, and improve the project with proper attribution.
