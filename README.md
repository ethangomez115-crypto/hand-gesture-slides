# Hand Gesture Slides

Control a presentation with simple hand gestures using your webcam, OpenCV and MediaPipe.

## Gestures
- Open palm: next slide
- Closed fist: previous slide
- Pause briefly between gestures to avoid repeated key presses

The app sends Right/Left arrow key presses to the active presentation window. Open your slides first and keep that window focused.

## Install and run
Python 3.10 or 3.11 is recommended.
```bash
python -m venv .venv
pip install -r requirements.txt
python slides.py
```

Allow webcam access when prompted. Press Q in the camera window to quit. Camera quality, lighting and hand position affect recognition.

## License
MIT