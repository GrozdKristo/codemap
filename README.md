# codemap

**Codemap** is a Python codebase visualizer that parses a project directory, extracts classes and functions, and generates a visual SVG graph of the structure using Graphviz.

## Features

- Recursively parses Python files
- Extracts classes and function names
- Renders a visual map using Graphviz
- CLI tool with simple interface

## Installation

```bash
pip install -r requirements.txt
```

Also install Graphviz system-wide:
```bash
sudo apt install graphviz
```

## Usage

```bash
python main.py map /path/to/your/project
```

This will output `codemap.svg` with the visual structure of your code.
