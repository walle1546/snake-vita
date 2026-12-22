from pathlib import Path
from zipfile import ZipFile
import argparse

# Replace this list for each game.
FILES = ["img/grass.png", "img/apple.png", "img/snake.png"]

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()

try:
    if args.source.is_dir():
        data = {name: (args.source / name).read_bytes() for name in FILES}
    else:
        with ZipFile(args.source) as archive:
            data = {name: archive.read(name) for name in FILES}
except (OSError, KeyError, ValueError) as error:
    raise SystemExit(f"Cannot read game data: {error}")

for name, content in data.items():
    path = args.output / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    print(f"Prepared: {name}")
