# Webcam-Based Shirt Size Suggestion

A Python computer-vision prototype that uses a webcam, OpenCV, and MediaPipe Pose to detect body landmarks, estimate visible shoulder breadth relative to user-provided height, and display a configurable demo shirt-size label.

> **Prototype limitation:** A front-facing RGB camera cannot measure body depth or chest circumference. This is an educational rough suggestion, not a validated clothing fit measurement. Size thresholds are placeholders and vary by brand.

## Features

- Live webcam capture with OpenCV
- Pose landmark detection with MediaPipe Pose
- Shoulder-span estimate scaled using entered height
- Configurable demo size thresholds
- Live preview with detected pose landmarks

## Requirements

- Python 3.10 or 3.11 (64-bit recommended)
- Webcam
- Windows, macOS, or Linux desktop

## Setup (Windows PowerShell)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

```powershell
python main.py --height-cm 170
```

If needed, choose another camera index: `python main.py --height-cm 170 --camera 1`. Keep your head and ankles visible, stand facing the camera, and press **Q** to exit.

## How it works

1. OpenCV reads and mirrors webcam frames.
2. MediaPipe Pose detects body landmarks.
3. The program estimates shoulder span relative to visible nose-to-ankle span and scales the ratio using entered height.
4. Configurable thresholds map the estimate to a demo size label.

Edit `SIZE_THRESHOLDS_CM` near the top of `main.py` to change demo boundaries. A practical sizing system needs calibration against a specific brand chart and evaluation with consented measurements across people, camera positions, clothing, and lighting. Depth data or multiple calibrated views would provide more complete measurements.

## Resume bullet

Built a real-time Python computer-vision prototype using OpenCV and MediaPipe Pose to detect body landmarks from webcam video, estimate shoulder breadth relative to user-provided height, and display a configurable shirt-size suggestion.

For a project report, presentation outline, interview explanation, and additional resume versions, see [`PROJECT_GUIDE.md`](PROJECT_GUIDE.md).
