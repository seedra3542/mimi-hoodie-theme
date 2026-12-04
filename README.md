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

## Background picture in VS Code

The extension adds `bg.jpg` faintly over the window when VS Code starts. The first time,
click **Quit VS Code** when it asks, then open VS Code again (reloading the window is
not enough). After a VS Code update it puts the picture back the same way.

To do this it edits one of VS Code's stylesheets, so VS Code may say the installation
"appears corrupt".

- Strength: the `mimiHoodie.background.opacity` setting (0.02 to 0.4, default 0.1).
- Off or on: **Mimi: Remove Background** and **Mimi: Apply Background** in the Command Palette.
- Uninstalling the extension removes the picture after VS Code restarts.

## Changing colors

Edit `syntax_map.py` or `palette.py`, run `python build.py`, and reinstall with `--force`.
