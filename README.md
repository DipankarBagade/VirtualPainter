# Virtual Painter

![Draw in the air. Your fingertip becomes the brush.](https://raw.githubusercontent.com/DipankarBagade/DipankarBagade/main/cards/0.svg)

[Python source](src/virtual_painter.py) · [Dependencies](requirements.txt)

## How it works

```mermaid
flowchart LR
    A["Webcam"] --> B["Track hand"] --> C["Locate fingertip"] --> D["Paint on canvas"]
```

Point your index finger at the webcam to draw. The program follows landmark 8 and blends each stroke into a persistent canvas.

## Run locally

Use a Python environment with webcam access. Run from the repository root.

```bash
python -m pip install opencv-python numpy "mediapipe==0.10.21"
python src/virtual_painter.py
```

Press **C** to clear the canvas and **Esc** to quit. The script uses the legacy MediaPipe Hands interface.

## Next experiments

- Use a pinch gesture to lift the brush between strokes.
- Smooth point coordinates to reduce jitter at low frame rates.
