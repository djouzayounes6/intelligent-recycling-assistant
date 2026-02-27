# Intelligent Recycling Assistant

Recognize waste categories from images and suggest how to sort them.

## Overview

A compact, runnable starter implementation of **Intelligent Recycling Assistant** with a modular
`src/` layout, a training or inference entry point, and unit tests.

## Features

- Clean separation between data, model, and orchestration layers
- Sensible defaults so experiments start quickly
- Tests covering the core logic
- Documented setup and usage

## Tech stack

Python, PyTorch, CNN, Pillow, Streamlit

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the root entry point (`train.py`, `run.py`, `reconstruct.py`, `cli.py`, or
`app.py`) and see module docstrings for details.

## Tests

```bash
pytest -q
```

## License

MIT
