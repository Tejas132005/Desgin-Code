# Python Turtle Designs

This repository contains Python turtle code designs.

## How Turtle Works

`turtle` is a built-in Python graphics library. Imagine a turtle holding a pen on a canvas:

- The turtle moves forward, backward, and turns left or right.
- When the pen is **down**, it draws a line as it moves. When the pen is **up**, it moves without drawing.
- Position is given as `(x, y)` coordinates, with `(0, 0)` at the centre of the window.
- Colours, pen size, and speed can be changed at any time.

Common commands:

| Command | What it does |
|---|---|
| `forward(n)` / `backward(n)` | Move the turtle by `n` pixels |
| `left(a)` / `right(a)` | Turn by `a` degrees |
| `goto(x, y)` | Move to a position |
| `penup()` / `pendown()` | Lift or lower the pen |
| `color("red")` | Set the pen colour |
| `pensize(w)` | Set the line width |
| `speed(0)` | Fastest drawing speed |
| `bgcolor("black")` | Set the background colour |
| `tracer(0)` and `update()` | Turn off animation and refresh the screen manually |
| `done()` | Keep the window open |

Minimal example:

```python
from turtle import *

bgcolor("black")
color("cyan")
for _ in range(4):
    forward(100)
    left(90)
done()
```

## Requirements

- Python 3.8 or later
- `turtle` and `tkinter` (both ship with the standard Python installer, so no `pip install` is needed)

Check your Python version:

```bash
python --version
```

### Installing Python

Download it from https://www.python.org/downloads/.

- **Windows / macOS:** use the installer. `tkinter` is included.
- **Linux (Debian/Ubuntu):** if you get a `No module named '_tkinter'` error, install it:

```bash
sudo apt update
sudo apt install python3 python3-tk
```

## Getting the Code

Clone the repository:

```bash
git clone <your-repo-url>
cd <repo-folder>
```

To get the latest changes later:

```bash
git pull
```

## Running a Design

```bash
python file_name.py
```

For example:

```bash
python butterfly.py
```

A turtle window opens and the design is drawn. Close the window to exit.

## Troubleshooting

| Problem | Fix |
|---|---|
| `No module named '_tkinter'` | Install `python3-tk` (Linux) or reinstall Python with Tcl/Tk enabled |
| Window closes immediately | Make sure the script ends with `done()` |
| Drawing is too slow | Use `speed(0)` or `tracer(0)` with `update()` |
| Drawing is cut off | Increase the window size with `setup(width, height)` or scale the design |