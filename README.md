# Shirt Size Estimator from Webcam (Computer Vision Prototype)

A Python/OpenCV prototype that uses MediaPipe Pose landmarks from a live webcam feed. It estimates visible shoulder breadth by scaling the pixel distance between shoulder landmarks against the person's entered height, then maps that estimate to a configurable demo size label.

## Important limitation

A single front-facing RGB camera cannot see body depth and therefore cannot accurately measure chest circumference. This project is an educational prototype and its size output is only a rough visual suggestion. The included shoulder thresholds are placeholders, not a recognized clothing standard. For a useful product, calibrate them against a specific brand's chart and evaluate with consented, measured data across people, camera positions, clothing, and lighting. A depth camera or multiple calibrated views would be needed for better body measurements.

## Requirements

- 64-bit Python 3.10 or 3.11 recommended
- A webcam
- Windows, macOS, or Linux desktop environment

## Setup

Open a terminal in this project directory and create a virtual environment:

### Windows PowerShell

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### macOS/Linux

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

Use your height in centimeters:

```bash
python main.py --height-cm 170
```

If your computer has more than one camera, choose an index:

```bash
python main.py --height-cm 170 --camera 1
```

Stand facing the camera far enough away to keep your head and both ankles visible. Keep your arms slightly away from your body so pose landmarks are easier to detect. Press **Q** in the preview window to exit.

## How it works

1. OpenCV reads webcam frames and mirrors them for the preview.
2. MediaPipe Pose locates body landmarks, including the shoulders, nose, and ankles.
3. The program estimates pixel shoulder span and visible head-to-ankle pixel height.
4. It converts shoulder span to an approximate centimeter value using the height you entered.
5. `recommend_size()` maps that estimate through editable demo thresholds in `main.py`.

## Adjusting the demo thresholds

Edit `SIZE_THRESHOLDS_CM` near the top of `main.py`. The number is the upper shoulder-width boundary for each label. Use measurements from a chosen clothing brand's chart and real evaluation data; different brands use different size definitions.

## Resume bullet

**Built a real-time Python computer-vision prototype using OpenCV and MediaPipe Pose to detect body landmarks from webcam video, estimate shoulder breadth from user height, and display a configurable shirt-size suggestion.**

Describe it as an experimental size suggestion prototype, since the front-camera estimate is not a direct chest measurement.

## Repository contents

- `main.py` — webcam pose detection and size suggestion
- `requirements.txt` — Python dependencies
- `README.md` — setup, usage, limitations, and project explanation
