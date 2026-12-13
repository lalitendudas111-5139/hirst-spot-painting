# Hirst Spot Painting

A Python project that recreates the style of Damien Hirst's spot paintings using the `turtle` graphics module. A colour palette is extracted from a reference image with `colorgram.py`, and the turtle then paints a grid of randomly coloured dots.

![Output](screenshot.png)

## Features

- Extracts a colour palette from any image using `colorgram.py`
- Filters out near-white background colours so every dot is visible
- Draws an evenly spaced grid of 20-pixel dots in randomly chosen palette colours
- Snake-style drawing path (left to right, then right to left) for efficient rows

## Project Structure

```
hirst-spot-painting/
├── main.py            # Draws the spot painting with turtle
├── color_list.py      # Extracts the colour palette from an image
├── requirements.txt   # Dependencies
├── screenshot.png     # Example output
└── README.md
```

## Requirements

- Python 3.8+
- [colorgram.py](https://pypi.org/project/colorgram.py/)

`turtle` ships with Python's standard library, so it needs no separate install.

## Installation

```bash
git clone https://github.com/<your-username>/hirst-spot-painting.git
cd hirst-spot-painting
pip install -r requirements.txt
```

## Usage

1. **Generate a palette (optional).** Place a reference image named `Hirst.jpg` in the project folder, then run:

   ```bash
   python color_list.py
   ```

   Copy the printed list of RGB tuples.

2. **Update the palette.** Paste that list into `colour_list` at the top of `main.py`. A default palette is already included, so you can skip steps 1 and 2 if you just want to try it.

3. **Run the painting:**

   ```bash
   python main.py
   ```

4. Click anywhere on the window to close it.

> The reference image is not included in this repository. Use any image you like.

## How It Works

1. `colorgram.extract()` reads the image and returns its dominant colours.
2. Each colour is converted to an `(r, g, b)` tuple, and near-white values are skipped.
3. In `main.py`, the turtle moves to the bottom-left of the canvas, then draws a row of dots (`dot(20, random_colour)`), spacing them 50 pixels apart.
4. At the end of each row it turns, moves up one step, and draws the next row in the opposite direction, repeating until the grid is complete (11 dots per row, 10 rows).

## Customisation

- **Dot size:** change the first argument of `tim.dot(20, ...)`.
- **Spacing:** change the `forward(50)` value in `move()`, `left()` and `right()`.
- **Grid size:** adjust the `range()` values in the loops.
- **Palette size:** change the number passed to `colorgram.extract(image, n)`.

## Acknowledgements

- Inspired by Damien Hirst's spot paintings.
- Built as part of the 100 Days of Code Python course (Day 18).

## License

This project is released under the MIT License.
