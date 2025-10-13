# 🎨 Virtual Painter using OpenCV + MediaPipe

A real-time **gesture-controlled virtual painting app** built with **OpenCV**, **MediaPipe**, and **Python**.  
Use your **index finger** as a virtual brush to draw in the air — no mouse, no touch!

---

## 🧠 Project Overview

This project uses **AI-based hand tracking** to detect the user’s hand and finger positions in real time.  
The index finger tip acts as a brush pointer, allowing you to draw on a virtual canvas directly through your webcam.

**Key Highlights:**
- ✋ Real-time hand detection and tracking using MediaPipe
- 🎨 Draw in the air using your index finger
- 🧹 Press **‘C’** to clear the canvas
- 🚪 Press **‘ESC’** to exit
- 🪄 Built purely with Python — no external hardware needed

---

## 🧩 Tech Stack

| Component | Description |
|------------|--------------|
| **Python** | Programming language |
| **OpenCV** | Real-time computer vision and image processing |
| **MediaPipe** | Hand and landmark detection |
| **NumPy** | Canvas and array manipulation |

---

## ⚙️ Installation & Setup

Clone the repository:

```bash
git clone https://github.com/DipankarBagade/VirtualPainter.git
cd VirtualPainter
```
Create a Virtual Environment:

```bash 
python -m venv venv
# Windows
venv\Scripts\activate
# OR macOS / Linux
source venv/bin/activate
```
Install Dependencies:

```bash
pip install opencv-python numpy mediapipe-silicon
```
(Or if using Python ≤ 3.12:)
```bash
pip install mediapipe
```
Run the Project:
```bash
python virtual_painter.py
```
---

## 🧠 How It Works (Logic Breakdown)

- Capture Frame: The webcam feed is read using OpenCV.
- Detect Hands: MediaPipe identifies hand landmarks (like fingertips).
- Track Index Finger: Coordinates of landmark 8 (index fingertip) are used as the drawing point.
- Draw on Canvas: A blank NumPy array (same size as frame) is used to draw persistent strokes.
- Merge Layers: The drawing canvas is combined with the webcam feed using cv2.addWeighted().

---

## 🕹️ User Controls

| Key   | Action               |
| ----- | -------------------- |
| `c`   | Clear the canvas     |
| `Esc` | Exit the application |

---

## 🚀 Future Enhancements

- 🖌️ Add color and brush-size selection via hand gestures
- ✋ Add eraser mode (using different fingers)
- 🎥 Integrate recording/screenshot feature
- 🧠 Add hand gesture classification with a CNN model

