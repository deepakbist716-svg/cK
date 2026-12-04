# Photo to Picture

A small Python command-line program that turns a portrait photo into a cartoon-style picture or a pencil-style sketch. The photo is processed locally; it is not uploaded anywhere.

## Setup

Python 3.9 or newer is recommended.

```bash
python -m pip install -r requirements.txt
```

## Usage

Make a cartoon picture (the default):

```bash
python photo_to_picture.py person.jpg person-cartoon.png
```

Make a pencil-style sketch:

```bash
python photo_to_picture.py person.jpg person-sketch.png --style sketch
```

The input can be a common image format supported by Pillow. Choose an output extension such as `.png` or `.jpg`.
