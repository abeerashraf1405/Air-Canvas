# ✋🎨 Air Canvas

Draw in mid-air using just your hand and a webcam! Air Canvas uses real-time hand tracking to turn your index finger into a virtual paintbrush — no mouse, stylus, or touchscreen required.

## Demo

> Raise your index finger to draw. Raise your index **and** middle finger together to enter selection mode and pick a color or clear the canvas.

## Features

- 🖐️ **Real-time hand tracking** powered by MediaPipe
- 🎨 **Color palette** — Blue, Green, Red, Yellow (plus a Clear button)
- ✏️ **Smooth, jitter-free drawing** using point interpolation
- 🧽 **Adjustable brush thickness** on the fly
- 💾 **Save your artwork** as a PNG with a single keypress
- 📊 **Live FPS counter**

## How It Works

Air Canvas uses [MediaPipe Hands](https://google.github.io/mediapipe/solutions/hands) to detect 21 hand landmarks per frame from your webcam feed. It tracks two key fingertips:

- **Index finger up only** → Drawing mode. Moves the brush and draws on the canvas.
- **Index + middle finger up** → Selection mode. Hover over the top menu bar to pick a color or clear the canvas.

The drawing is kept on a separate canvas layer and blended with the live camera feed each frame, so your strokes persist across the video stream.

## Requirements

- Python 3.8+
- A webcam

### Dependencies

```
opencv-python
mediapipe
numpy
```

## Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/air-canvas.git
cd air-canvas

# (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install opencv-python mediapipe numpy
```

## Usage

```bash
python aircanva.py
```

A window titled **"Abeer's Air Canvas"** will open showing your webcam feed with the drawing overlay.

### Controls

| Action | How |
|---|---|
| Draw | Raise only your **index finger** and move it |
| Select color / Clear | Raise **index + middle finger**, hover over the top menu |
| Increase brush thickness | Press `+` |
| Decrease brush thickness | Press `-` |
| Save drawing as PNG | Press `s` |
| Quit | Press `q` |

Saved drawings are written to the `air_canvas_saves/` folder with a timestamped filename (e.g. `drawing_1721834521.png`).

## Project Structure

```
air-canvas/
├── aircanva.py          # Main application
├── air_canvas_saves/    # Auto-created folder for saved drawings
└── README.md
```

## Tech Stack

- [OpenCV](https://opencv.org/) — video capture, drawing, and image processing
- [MediaPipe](https://google.github.io/mediapipe/) — hand landmark detection
- [NumPy](https://numpy.org/) — canvas array manipulation

## Known Limitations

- Works best with a single, clearly visible hand and good lighting
- Fast hand movements may cause minor tracking gaps
- Currently supports one hand at a time (`max_num_hands=1`)

## Future Improvements

- [ ] Add more colors and a custom color picker
- [ ] Support shape tools (lines, rectangles, circles)
- [ ] Add an undo/redo feature
- [ ] Two-hand support for multi-user drawing
- [ ] Export drawing as a transparent PNG

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Made with ✋ and 🎨 by **Abeer Ashraf**
