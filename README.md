# 🚦 GTSRB-Based Intelligent Driver Assistance Module

An AI-powered Driver Assistance Module that detects and classifies traffic signs using a Convolutional Neural Network (CNN) trained on the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset. The system integrates traffic sign recognition with a simulated vehicle decision engine to support safer driving decisions.

## 📌 Project Overview

The GTSRB Driver Assistance Module is designed to recognize traffic signs from images and provide meaningful driving-related information.

Using Deep Learning and Computer Vision, the system identifies traffic signs and combines the predictions with simulated vehicle parameters such as speed and weather conditions to generate contextual driving recommendations.

## ✨ Key Features

- **Traffic Sign Recognition:** Identifies and classifies traffic signs using a CNN model.
- **Deep Learning:** Trained on the German Traffic Sign Recognition Benchmark (GTSRB) dataset.
- **High Accuracy:** Achieved approximately 99% training/validation accuracy and 97–99% test accuracy.
- **REST API:** Flask-based API for processing images and returning predictions.
- **Interactive Dashboard:** Streamlit dashboard for visualizing predictions and system outputs.
- **Decision Engine:** Combines detected traffic signs with simulated vehicle speed and weather conditions.
- **Real-Time Prediction Workflow:** Supports image-based traffic sign classification.

## 🧠 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow / Keras |
| Computer Vision | OpenCV |
| Dataset | GTSRB |
| Backend | Flask |
| Frontend / Dashboard | Streamlit |
| Data Processing | NumPy, Pandas |
| Visualization | Matplotlib |

## 🏗️ System Architecture

The system follows this workflow:

1. **Image Input:** A traffic sign image is provided to the system.
2. **Preprocessing:** The image is resized, normalized, and prepared for model inference.
3. **CNN Model:** The trained CNN model extracts features and classifies the traffic sign.
4. **Prediction:** The system identifies the corresponding traffic sign class.
5. **Decision Engine:** The detected sign is evaluated alongside simulated vehicle speed and weather conditions.
6. **Output:** The system generates the prediction and relevant driving recommendations.
7. **Visualization:** Results are displayed through the Streamlit dashboard.

## 📊 Model Performance

| Metric | Performance |
|---|---|
| Training Accuracy | ~99% |
| Validation Accuracy | ~99% |
| Test Accuracy | ~97–99% |
| Model Architecture | CNN |
| Dataset | GTSRB |

*Note: Performance values are approximate and should be verified against the final evaluation results.*

## 📂 Project Structure

```text
GTSRB-Driver-Assistance-Module/
│
├── dataset/
│   └── GTSRB/
│
├── model/
│   └── traffic_sign_model
│
├── app.py
├── api.py
├── train.py
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above is a suggested layout. Adjust filenames and directories to match your actual repository.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/GTSRB-Driver-Assistance-Module.git
```

### 2. Navigate to the Project Directory

```bash
cd GTSRB-Driver-Assistance-Module
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask API

```bash
python api.py
```

### 6. Launch the Streamlit Dashboard

```bash
streamlit run app.py
```

## 🚀 Applications

- Intelligent Driver Assistance Systems (ADAS)
- Automated Traffic Sign Recognition
- Road Safety Applications
- Smart Transportation Systems
- Computer Vision-based Automotive Solutions

## 🔮 Future Enhancements

- Integrate live camera-based traffic sign detection.
- Incorporate GPS-based road information.
- Integrate real-time vehicle speed data.
- Deploy the model on edge devices.
- Extend the system with object detection for pedestrians and vehicles.
- Integrate with an actual vehicle control or warning system.

## ⚠️ Disclaimer

This project is an academic and experimental prototype. Vehicle parameters and driving recommendations are simulated. It is not a certified automotive safety system and should not be used as a replacement for real-world driver assistance or safety mechanisms.

## 👨‍💻 Author

**Nihal Karkera**

B.Tech – Artificial Intelligence and Machine Learning

Srinivas University Institute of Engineering and Technology

---

⭐ If you find this project interesting, consider giving the repository a star!

## 🏢 Internship Project

This project was developed as part of my **Artificial Intelligence and Machine Learning Internship at Accolade Tech Solutions Pvt. Ltd.**

During the internship, I worked on developing a **GTSRB-Based Intelligent Driver Assistance Module**, applying concepts of Deep Learning, Computer Vision, and CNN-based image classification to a practical automotive use case.

The project involved:
- Understanding and working with the German Traffic Sign Recognition Benchmark (GTSRB) dataset.
- Designing, training, and evaluating a CNN-based traffic sign classification model.
- Developing a Flask REST API for model integration.
- Building an interactive Streamlit dashboard.
- Implementing a decision engine using simulated vehicle speed and weather conditions.

This project provided practical exposure to applying AI/ML techniques to real-world problem statements in an industry-oriented development environment.

**Organization:** Accolade Tech Solutions Pvt. Ltd.  
**Internship Domain:** Artificial Intelligence & Machine Learning  
**Project:** GTSRB-Based Intelligent Driver Assistance Module
