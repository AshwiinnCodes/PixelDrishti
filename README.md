<div align="center">

# PixelDrishti

**When pixels learn to look back.**

A cinematic ASCII animation that turns scattered symbols into a lifelike gaze.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image%20Processing-333333)
![Creative coding](https://img.shields.io/badge/Creative-Coding-555555)

[See how it works](#how-it-works) · [Run locally](#quick-start) · [Make it yours](#customization)

![PixelDrishti animated demo](assets/demo.gif)

*Thousands of characters. One expressive gaze.*

</div>

---

## About

**Drishti** (दृष्टि) means sight or vision. PixelDrishti explores the intersection of image processing, generative motion and visual art: a grayscale eye portrait emerges from a cloud of scattered ASCII symbols, blinks, and repeats in a cinematic loop. The original near-monochrome palette uses warm-white glyphs on a dark background.

No camera, video file, API key, or external model is needed at runtime.

## What makes it special

- **Particle reveal:** scattered characters converge into an organized grid.
- **Photographic ASCII rendering:** image brightness determines the density of each monospaced glyph.
- **Animated gaze:** subtle horizontal motion and simulated blinking keep the portrait alive.
- **Monochrome aesthetic:** high-contrast warm-white glyphs on a dark canvas.
- **Fullscreen playback:** an immersive black canvas with keyboard controls.

## Quick start

### Windows — one click

1. Download or clone this repository.
2. Open the folder containing `main.py`.
3. Double-click `start.bat`.

The launcher checks Python and installs the required libraries if missing.

### VS Code / terminal

Requires Python 3.10+ with Tkinter available.

```bash
python -m pip install -r requirements.txt
python main.py
```

On Windows, if `python` is not recognized, try `py -3` instead. Tkinter is included with typical Windows python.org installations; some Linux installations require a separate Tkinter package.

| Key | Action |
| --- | --- |
| Esc | Exit |
| Space | Pause / resume |
| R | Restart the animation |
| F11 | Toggle fullscreen |

## How it works

```mermaid
flowchart LR
    A[Grayscale eye image] --> B[Sampling and simulated blink]
    B --> C[Pixel brightness to ASCII glyph]
    C --> D[Particle convergence]
    D --> E[Fullscreen monochrome rendering]
```

1. **Sample:** a bundled generated photograph is sampled into a character grid.
2. **Map:** normalized brightness is mapped to characters from ` .:-=+*#%@`.
3. **Animate:** each glyph follows an interpolated trajectory to its final position.
4. **Blink:** a localized image-coordinate warp closes and reopens the eyelids.
5. **Render:** Pillow composites the glyphs; Tkinter displays the frames.

The target animation is 30 FPS, subject to hardware and display performance. No live eye tracking or machine-learning inference is performed.

## Customization

Adjust these constants at the top of `main.py`:

| Setting | Default | Purpose |
| --- | --- | --- |
| `FPS` | 30 | Target frame rate |
| `RAMP` | ` .:-=+*#%@` | Character density scale |
| `LOOP_SECONDS` | 14 | Duration of each animation loop |

The blink coordinates are tuned to the included portrait; replacing it with a different eye image may require adjusting the warp parameters.

## Project structure

```text
PixelDrishti/
├── assets/
│   ├── eyes.png
│   ├── demo.gif
│   └── preview.png
├── tests/
│   └── test_animation.py
├── main.py
├── requirements.txt
├── start.bat
├── .gitignore
└── README.md
```

## Tests

Run the headless rendering tests without opening a GUI:

```bash
python -m unittest discover -s tests -v
```

## Credits

The bundled eye photograph was generated for this project. The animation is an independent implementation of a particle-to-ASCII visual effect inspired by a reference reel. The blink is simulated through image warping, rather than prerecorded footage.

---

<div align="center">

**Built with code, curiosity, and creativity.**

If this project caught your eye, consider starring the repository or sharing your own creative coding variation.

</div>
