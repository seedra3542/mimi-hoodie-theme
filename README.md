# Mimi Hoodie

A chocolate-brown dark theme for VS Code and Visual Studio, with colors inspired by
Mimi art.

## Art credits

- `art/`: by Typh ([ko-fi.com/typh](https://ko-fi.com/typh))
- `bg.jpg`: by @qloofie

The artwork belongs to its artists and is shared here with permission. Please don't
repost or reuse it without asking them.

## VS Code

```powershell
code --install-extension dist/mimi-hoodie-theme-vscode.vsix
```

Then press `Ctrl+K`, `Ctrl+T` and choose **Mimi Hoodie**.

## Visual Studio 2022 or later (untested)

Double-click `dist/mimi-hoodie-theme-visualstudio.vsix`, then pick **Mimi Hoodie** in the
theme settings.

## Background picture for VS Code (optional, Windows)

Needs Python. It uses the included `bg.jpg`; replace that file to use another picture.

```powershell
pip install pillow
```

```powershell
python background.py apply --opacity 0.10
```

This edits one of VS Code's stylesheets, so VS Code may say the installation "appears
corrupt". Updates remove the picture. Undo it with `python background.py remove`.

## Changing colors

Edit `syntax_map.py` or `palette.py`, run `python build.py`, and reinstall with `--force`.
