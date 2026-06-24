# EMG-Based Wrong Posture Muscle Strain Detector with Cloud Integration

An IoT-based wearable system that detects poor posture and muscle strain by monitoring muscle activity using EMG sensors. The system uses an ESP32 microcontroller for real-time processing and integrates with Firebase for cloud-based monitoring and data visualization.

## 📌 Project Overview

Poor posture and prolonged muscle strain can lead to back pain, fatigue, and musculoskeletal disorders. This project provides an affordable, real-time monitoring system that continuously acquires EMG signals from upper back muscles, analyzes muscle activity, and alerts users when abnormal strain or poor posture is detected.

## ⚠️ Note

The Firebase backend used during development is currently inactive. Firebase credentials and production database exports have been removed from this repository for security reasons. A sample dataset is included for educational and demonstration purposes.

## 🧪 Simulation & Testing

- `game.py` uses randomly generated EMG values to simulate sensor readings for graph visualisation and testing.
- `main.py` supports both simulated and real hardware modes.
- When `USE_MOCK_DATA = True`, synthetic EMG values are generated for dashboard development and demonstrations.
- When `USE_MOCK_DATA = False`, real-time EMG readings are acquired from the ESP32 and MyoWare sensors through serial communication.
- Firebase configuration values in this repository are placeholders and must be replaced with your own Firebase credentials before deployment.

## 🎯 Future Enhancements

## ✨ Features

* Real-time EMG signal acquisition
* Poor posture and muscle strain detection
* OLED/LCD-based live status display
* Audible alerts using a piezo buzzer
* Live dashboard for monitoring EMG readings
* Cloud-based data logging using Firebase
* Calibration support through a push button
* Lightweight and low-cost wearable design

## 🛠️ Hardware Components

* ESP32 DevKit V1
* 2 × MyoWare EMG Sensors
* 0.96-inch I2C OLED Display
* Green LED (Correct Posture Indicator)
* Red LED (Poor Posture Indicator)
* Piezo Buzzer
* Push Button
* Arduino IDE
* 5V Rechargeable Battery Module
* Connecting Wires and Breadboard

## 📸 Project Images

### System Architecture
Overall architecture of the EMG-based posture monitoring system and data flow.

<p align="center">
  <img src="docs/system-architecture.png" alt="System Architecture" width="700">
</p>

### Hardware Setup
Physical implementation of the prototype using sensors, ESP32, and output devices.

<p align="center">
  <img src="docs/hardware-setup.png" alt="Hardware Setup" width="700">
</p>

### Tinkercad Prototype
This represents an early Tinkercad-based prototype used for testing EMG monitoring and alert logic. The final implementation utilizes an ESP32 microcontroller with Firebase cloud integration.

<p align="center">
  <img src="docs/tinkercad-prototype.png" alt="Tinkercad Prototype" width="700">
</p>


## 💻  Software & Technologies

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)

![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)

![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)

![Firebase](https://img.shields.io/badge/Firebase-FFCA28?logo=firebase&logoColor=black)

![ESP32](https://img.shields.io/badge/ESP32-E7352C?logo=espressif&logoColor=white)
![IoT-Architecture-blue)


## 📂 Project Structure

```text
EMG-Based-Wrong-Posture-Muscle-Strain-Detector/
├── backend/
│   ├── main.py
│   ├── game.py
│   └── scripts/
├── frontend/
│   ├── index.html
│   ├── styles/
│   │   ├── dashboard.css
│   │   ├── icon.png
│   │   └── screenshots...
│   └── scripts/
│       └── app.js
├── docs/
│   ├── circuit-diagram.png
│   ├── system-architecture.png
│   ├── hardware-setup.png
│   └── tinkercad-prototype.png
├── data/
│   └── sample_emg_data.json
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 Sample EMG Data

```json
{
  "emg": {
    "timestamp": 1748719346,
    "value": 771,
    "unit": "ADC",
    "posture": "Poor"
  }
}
```

## 🔄 System Workflow

1. EMG sensors acquire muscle activity signals from the upper back.
2. ESP32 processes and analyzes the sensor readings.
3. The system determines whether the posture is normal or strained.
4. LEDs and the buzzer provide immediate feedback.
5. Data is transmitted to Firebase through Wi-Fi.
6. Users monitor EMG values using the web dashboard.
7. Firebase configuration values have been replaced with placeholders for security reasons. Create your own Firebase project and update the configuration before running the application.

## ⚠️ Note

The Firebase backend used during development is currently inactive. Firebase credentials and production database exports have been removed from this repository for security reasons. A sample dataset is included for educational and demonstration purposes.

## 🎯 Future Enhancements

* Mobile application integration
* Machine learning-based posture classification
* Historical data analytics and visualization
* Wearable miniaturised hardware design
* Personalised posture correction recommendations


## 👨‍💻 Author

**Suyash Singh**
B.Tech Computer Science & Engineering
Galgotias University
GitHub: https://github.com/suyashsingh7cse

## 📄 Copyright

© 2026 Suyash Singh. All Rights Reserved.
