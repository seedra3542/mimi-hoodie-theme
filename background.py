"""Lays bg.jpg faintly over the whole VS Code window.

    python background.py apply              add or update the background
    python background.py apply --opacity 0.15
    python background.py remove             put VS Code's file back as it was

This edits one CSS file inside VS Code. VS Code may then warn that the
installation "appears corrupt", and every VS Code update undoes the change.
"""

import argparse
import base64
import io
import os
import re
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
START = b"\n/* mimi-background:start */\n"
END = b"\n/* mimi-background:end */\n"
BLOCK = re.compile(re.escape(START) + b".*?" + re.escape(END), re.DOTALL)


def find_css():
    installs = [
        Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Microsoft VS Code",  # user install
        Path(os.environ["PROGRAMFILES"]) / "Microsoft VS Code",  # system install
    ]
    tail = "resources/app/out/vs/workbench/workbench.desktop.main.css"
    found = [path for root in installs for pattern in (tail, "*/" + tail) for path in root.glob(pattern)]
    if not found:
        raise SystemExit("Could not find VS Code. Pass its stylesheet with --css.")
    return max(found, key=lambda path: path.stat().st_mtime)


def find_image():
    for folder in (HERE, HERE.parent):
        if (folder / "bg.jpg").is_file():
            return folder / "bg.jpg"
    raise SystemExit(f"Put a picture named bg.jpg in {HERE}")


def css_block(opacity):
    image = Image.open(find_image()).convert("RGB")
    image.thumbnail((1920, 1920))
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=85)
    data = base64.b64encode(buffer.getvalue()).decode("ascii")
    rule = (
        '.monaco-workbench::after{content:"";position:fixed;inset:0;'
        "pointer-events:none;z-index:100000;"
        f"opacity:{opacity};"
        f'background:url("data:image/jpeg;base64,{data}") center/cover no-repeat}}'
    )
    return START + rule.encode("ascii") + END


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("action", choices=["apply", "remove"])
    parser.add_argument("--opacity", type=float, default=0.10, help="0.02 to 0.4 (default 0.10)")
    parser.add_argument("--css", type=Path, help="patch this file instead of the installed one")
    args = parser.parse_args()
    if not 0.02 <= args.opacity <= 0.4:
        parser.error("opacity must be between 0.02 and 0.4, or the code becomes unreadable")

    target = args.css or find_css()
    clean = BLOCK.sub(b"", target.read_bytes())
    if args.action == "apply":
        target.write_bytes(clean + css_block(args.opacity))
        print(f"Background added at opacity {args.opacity}.")
    else:
        target.write_bytes(clean)
        print("Background removed.")
    print(f"File: {target}\nFully close VS Code and open it again to see the change.")


if __name__ == "__main__":
    main()
