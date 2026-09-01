<p align="center">
  <img src="./assets/cover.png" alt="Project Cover" />
</p>
<div align="center">

# 🚗 Vehicle Counting System

### Computer Vision Based Traffic Density Analysis

A computer vision project designed to detect and count vehicles from traffic footage and provide traffic-density information for intelligent transportation systems.

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-111F68?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Computer Vision](https://img.shields.io/badge/Computer_Vision-AI-FF6F00?style=for-the-badge)
![Smart Traffic](https://img.shields.io/badge/Smart_Traffic-Analytics-2EA44F?style=for-the-badge)

</div>

---

## Overview

This project focuses on detecting and counting vehicles from traffic images or video streams using computer vision.

The system is intended to provide traffic-density information that can be used as an input for intelligent traffic management applications.

It complements the Ambulance Detection Model by providing normal traffic-flow information while the ambulance detector handles emergency vehicle prioritization.

---

## Problem

Fixed-time traffic lights do not adapt to changing road conditions.

Traffic density can vary significantly depending on:

- Time of day
- Road conditions
- Traffic incidents
- Number of vehicles
- Intersection load
- Special events

A computer vision based vehicle counting system can provide real-time traffic information and help traffic-control systems make more intelligent decisions.

---

## System Concept

```mermaid
flowchart LR
    A[Camera / Video Feed] --> B[Frame Processing]
    B --> C[Vehicle Detection]
    C --> D[Detected Vehicles]
    D --> E[Vehicle Counting]
    E --> F[Traffic Density Analysis]
    F --> G[Traffic Decision Engine]
    G --> H[Traffic Signal Control]
```

---

## Key Features

- Vehicle detection
- Vehicle counting
- Traffic video analysis
- Image frame processing
- Computer vision based traffic monitoring
- Traffic density estimation
- Detection visualization
- Smart traffic system integration
- Real-time processing potential
- AI-assisted traffic analysis

---

## Tech Stack

| Area | Technology |
|---|---|
| Programming Language | Python |
| Object Detection | YOLO |
| Computer Vision | OpenCV |
| AI / ML | Deep Learning |
| Input | Images / Video |
| Application Area | Traffic Analysis |
| System Type | Intelligent Transportation |

---

## Processing Pipeline

```text
Traffic Camera / Video
          ↓
     Frame Capture
          ↓
   Image Processing
          ↓
   Vehicle Detection
          ↓
  Detection Filtering
          ↓
   Vehicle Counting
          ↓
 Traffic Density Data
          ↓
Traffic Control System
```

---

## Smart Traffic Architecture

This project can be combined with the ambulance detection system to create a broader intelligent traffic solution.

```mermaid
flowchart TD
    A[Traffic Camera] --> B[Vehicle Counting Model]
    A --> C[Ambulance Detection Model]

    B --> D[Traffic Density]
    C --> E[Emergency Vehicle Status]

    D --> F[Decision Engine]
    E --> F

    F --> G{Emergency Vehicle?}

    G -- Yes --> H[Emergency Priority]
    G -- No --> I[Density Based Traffic Control]

    H --> J[Traffic Light Controller]
    I --> J
```

---

## Role in the Smart Traffic System

The vehicle counting component answers questions such as:

- How many vehicles are currently present?
- Which road has higher traffic density?
- How busy is the intersection?
- Should green-light duration be adjusted?
- How does traffic load change over time?

The ambulance detector provides an additional emergency-priority signal.

Together, the two components can support a dynamic traffic management strategy.

---

## Example Use Cases

- Intelligent intersections
- Traffic density monitoring
- Smart city projects
- Road traffic analytics
- Dynamic traffic-light timing
- Vehicle flow analysis
- Traffic camera processing
- Computer vision research
- Intelligent transportation systems

---

## Detection Workflow

1. Traffic footage is provided to the application.
2. The video is processed frame by frame.
3. The object detection model analyzes each frame.
4. Vehicles are identified.
5. Detection results are processed.
6. Vehicles are counted.
7. Count information is converted into traffic-density data.
8. Density information can be forwarded to another traffic-control component.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/emircankaradeniz/Count_Vehicle.git
cd Count_Vehicle
```

### Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

If the repository contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

For a typical Python computer vision environment:

```bash
pip install ultralytics opencv-python
```

---

## Running the Project

Use the actual Python entry file included in the repository.

Typical execution:

```bash
python main.py
```

If the project uses another entry filename, execute that file instead.

---

## Output

Depending on the current implementation, the system can provide:

- Detected vehicle bounding boxes
- Vehicle count
- Detection confidence
- Processed frames
- Traffic-density information
- Visual traffic analysis

---

## Performance Considerations

Vehicle detection and counting performance can depend on:

- Model size
- Input resolution
- Video frame rate
- Camera position
- Lighting conditions
- Traffic density
- Detection confidence threshold
- Available CPU/GPU resources

For real-time deployment, performance should be benchmarked using the target hardware and camera configuration.

---

## What This Project Demonstrates

This project demonstrates experience with:

- Python
- Computer Vision
- Object Detection
- YOLO
- OpenCV
- Video processing
- Traffic analytics
- AI-based automation
- Intelligent transportation systems
- Smart city concepts

---

## Related Project

### 🚑 Ambulance Detection Model

The companion ambulance detection project identifies emergency vehicles and can provide an emergency-priority signal to the traffic management system.

[View Ambulance Detection Model](https://github.com/emircankaradeniz/Ambulance_Detector_Model)

### Combined System

```text
Vehicle Counting
      +
Ambulance Detection
      ↓
Traffic Decision Engine
      ↓
Dynamic Traffic Signals
```

---

## Future Improvements

Potential improvements include:

- Vehicle tracking
- Direction-based counting
- Vehicle type classification
- Lane-based traffic analysis
- Real-time IP camera integration
- Historical traffic analytics
- Traffic-density dashboard
- Raspberry Pi deployment
- Edge AI optimization
- ONNX model export
- GPU acceleration
- Multi-camera support
- Multi-intersection management

---

## Repository

[View the project on GitHub](https://github.com/emircankaradeniz/Count_Vehicle)

---

## Author

**Emircan Karadeniz**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Emircan_Karadeniz-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/emircankaradeniz/)
[![GitHub](https://img.shields.io/badge/GitHub-emircankaradeniz-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/emircankaradeniz)

---

<div align="center">

### Computer vision for smarter and more adaptive traffic systems.

</div>
