# GameOfLife

A Python implementation of Conway's Game of Life with color-aware cells and a Pygame-based interactive editor.

## Project structure

- `cell.py`: `Cell` class with Conway update rules, color mixing, and color channel control.
- `grid.py`: `Grid` class with toroidal neighbor wrapping, tick logic, and display helper.
- `game.py`: `Game` wrapper around `Grid` with seeding and tick behavior.
- `main.py`: Pygame application that lets you place cells, start/stop simulation, and adjust color channels.
- `__init__.py`: package exports for `Cell`, `Grid`, `Game`.
- `requirements.txt`: required dependencies.

## Features

- Game of Life rules: alive stays with 2-3 neighbors, births at 3, death otherwise.
- Color blending from live neighbors using average + jitter.
- Interactive controls:
  - Arrow keys: move cursor
  - `SPACE`: toggle simulation on/off
  - `ENTER`: single-step when simulation is stopped
  - `R/G/B`: toggle red/green/blue channel on cursor cell
  - `X`: clear selected cell color (cell dead if no color)
  - `S`: step simulation once
  - `C`: clear grid
  - Mouse click: move cursor only (cell toggling disabled)

## Requirements

- Python 3.10+ (or compatible)
- `pygame`

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Notes

- `main.py` uses the `Game` class from `game.py`, which in turn uses `Grid` and `Cell`.
- `Grid` uses wrapping edges (toroidal behavior)."}