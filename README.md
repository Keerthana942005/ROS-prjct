# 🌊 Autonomous Underwater Hazard Detection System using ROS 2

> A ROS 2-based autonomous underwater hazard detection system that integrates computer vision, ultrasonic sensing, Arduino, and Raspberry Pi to detect hazardous objects in underwater environments and provide real-time monitoring.

---

## 📌 Overview

The Autonomous Underwater Hazard Detection System is designed to assist in monitoring underwater environments by detecting hazardous objects using computer vision and sensor data. The system integrates ROS 2 communication, Raspberry Pi, Arduino, and camera modules to process sensor information in real time and alert users when hazards are detected.

This project demonstrates the use of robotics middleware (ROS 2) for distributed communication between multiple hardware and software components while providing a scalable architecture for underwater monitoring applications.

---

# ✨ Features

- 🤖 ROS 2 based modular architecture
- 📷 Real-time camera streaming
- 🔍 Hazard detection using Computer Vision
- 📏 Ultrasonic distance measurement
- 🔌 Arduino-Raspberry Pi communication
- 🚨 LED and Buzzer alerts
- 📡 ROS Topics and Publishers/Subscribers
- ⚡ Modular launch files
- 📊 Real-time monitoring

---

# 🏗️ System Architecture

```
                Camera
                  │
                  ▼
        Camera ROS Node
                  │
                  ▼
      Hazard Detection Node
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
 Arduino Node          ROS Topics
        │
 Ultrasonic Sensor
 LED
 Buzzer
 Servo Motor
```

---

# 📂 Project Structure

```text
autonomous-underwater-hazard-detection/

│
├── launch/
│   └── arduino_system.launch.py
│
├── src/
│   ├── camera_node.py
│   ├── hazard_detector_node.py
│   ├── arduino_reader.py
│   └── distance_publisher.py
│
├── arduino/
│   └── arduino_hazard_system.ino
│
├── images/
│
├── docs/
│
├── package.xml
├── setup.py
├── README.md
└── LICENSE
```

---

# 🛠️ Technologies Used

## Robotics

- ROS 2 Humble
- rclpy
- Gazebo
- RViz

## Programming

- Python
- Arduino C++

## Hardware

- Raspberry Pi
- Arduino Uno
- Ultrasonic Sensor
- Camera Module
- LED
- Buzzer
- Servo Motor

## Computer Vision

- OpenCV

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/autonomous-underwater-hazard-detection.git
```

Navigate to the workspace

```bash
cd ros2_ws
```

Build the package

```bash
colcon build
```

Source the workspace

```bash
source install/setup.bash
```

Launch the system

```bash
ros2 launch your_package_name arduino_system.launch.py
```

---

# 📡 ROS Nodes

| Node | Purpose |
|------|---------|
| Camera Node | Captures live video |
| Hazard Detector Node | Detects underwater hazards |
| Arduino Node | Reads sensor values |
| Distance Publisher | Publishes ultrasonic distance |

---

# 📢 ROS Topics

| Topic | Description |
|-------|-------------|
| `/camera/image` | Camera frames |
| `/distance` | Ultrasonic sensor data |
| `/hazard` | Hazard detection results |

---

# 🔌 Hardware Components

- Raspberry Pi
- Arduino Uno
- Camera Module
- Ultrasonic Sensor
- LED
- Buzzer
- Servo Motor
- DC Motor (optional)

---

# 📸 Screenshots

Create an **images** folder and add screenshots such as:

```
images/
├── rviz.png
├── gazebo.png
├── camera.png
├── detection.png
├── hardware.png
```

Example

```markdown
## Camera Feed

![Camera](images/camera.png)

## Hazard Detection

![Detection](images/detection.png)

## Hardware Setup

![Hardware](images/hardware.png)
```

---

# 🎥 Demo

Add a short GIF or video demonstrating:

- Launching ROS nodes
- Live camera feed
- Hazard detection
- Arduino response
- LED/Buzzer activation

---

# 🔒 Future Improvements

- YOLOv8 underwater object detection
- Deep learning-based hazard classification
- Autonomous navigation
- Sonar integration
- SLAM for underwater mapping
- Cloud monitoring dashboard
- Mobile application
- GPS surface tracking
- AI-based risk prediction

---

# 👨‍💻 Authors

**Keerthana N**

B.Tech Computer Science and Engineering (Artificial Intelligence)

Amrita Vishwa Vidyapeetham

---

# 📄 License

This project is developed for educational and research purposes.

---

# ⭐ If you found this project useful, consider giving it a star!
