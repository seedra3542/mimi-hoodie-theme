"""Builds the Mimi theme for VS Code and Visual Studio. Run: python build.py"""

import json
import struct
import uuid
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

from palette import ACCENTS, UI
from syntax_map import SYNTAX

ROOT = Path(__file__).parent
NAME = "Mimi Hoodie"
ID = "mimi-hoodie-theme"
VERSION = "0.2.1"
PUBLISHER = "local"
ROLES = ("comment", "keyword", "function", "type", "string", "number")


def resolve(syntax):
    """Turns role -> color name into role -> hex, with a readable error."""
    problems = [
        f"  {role}: {syntax.get(role)!r}"
        for role in ROLES
        if syntax.get(role) not in ACCENTS
    ]
    if problems:
        raise SystemExit(
            "Fill in syntax_map.py first. These roles need a color name:\n"
            + "\n".join(problems)
            + "\nChoices: " + ", ".join(ACCENTS)
        )
    return {role: ACCENTS[syntax[role]] for role in ROLES}


def contrast(a, b):
    """WCAG contrast ratio between two #RRGGBB colors."""
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b_ = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b_

    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


# ---------------------------------------------------------------- VS Code

def vscode_theme(s):
    u, a = UI, ACCENTS
    colors = {
        "foreground": u["fg"],
        "focusBorder": u["hair"],
        "selection.background": u["hair"] + "99",
        "descriptionForeground": u["fg_dim"],
        "errorForeground": a["blush"],
        "editor.background": u["bg"],
        "editor.foreground": u["fg"],
        "editorCursor.foreground": a["peach"],
        "editor.selectionBackground": u["cocoa"],
        "editor.inactiveSelectionBackground": u["cocoa"] + "80",
        "editor.lineHighlightBackground": u["hoodie"] + "66",
        "editor.findMatchBackground": a["ginger"] + "66",
        "editor.findMatchHighlightBackground": a["ginger"] + "33",
        "editorLineNumber.foreground": u["muted"],
        "editorLineNumber.activeForeground": a["peach"],
        "editorIndentGuide.background1": u["hoodie"],
        "editorIndentGuide.activeBackground1": u["hair"],
        "editorWhitespace.foreground": u["cocoa"],
        "editorBracketMatch.border": a["peach"],
        "editorBracketHighlight.foreground1": a["peach"],
        "editorBracketHighlight.foreground2": a["bone_blue"],
        "editorBracketHighlight.foreground3": a["mauve"],
        "editorError.foreground": a["blush"],
        "editorWarning.foreground": a["ginger"],
        "editorInfo.foreground": a["bone_blue"],
        "editorGutter.addedBackground": a["pill_green"],
        "editorGutter.modifiedBackground": a["bone_blue"],
        "editorGutter.deletedBackground": a["blush"],
        "editorWidget.background": u["sock"],
        "editorWidget.border": u["cocoa"],
        "editorSuggestWidget.selectedBackground": u["cocoa"],
        "editorGroupHeader.tabsBackground": u["sock"],
        "editorGroup.border": u["ink"],
        "tab.activeBackground": u["bg"],
        "tab.activeForeground": u["fg"],
        "tab.activeBorderTop": a["peach"],
        "tab.inactiveBackground": u["sock"],
        "tab.inactiveForeground": u["muted"],
        "tab.border": u["ink"],
        "titleBar.activeBackground": u["ink"],
        "titleBar.activeForeground": u["fg"],
        "titleBar.inactiveBackground": u["ink"],
        "activityBar.background": u["ink"],
        "activityBar.foreground": a["peach"],
        "activityBar.inactiveForeground": u["muted"],
        "activityBarBadge.background": a["peach"],
        "activityBarBadge.foreground": u["ink"],
        "sideBar.background": u["sock"],
        "sideBar.foreground": u["fg_dim"],
        "sideBarTitle.foreground": u["fg"],
        "sideBarSectionHeader.background": u["hoodie"],
        "list.activeSelectionBackground": u["cocoa"],
        "list.activeSelectionForeground": u["fg"],
        "list.inactiveSelectionBackground": u["hoodie"],
        "list.hoverBackground": u["hoodie"] + "99",
        "list.highlightForeground": a["peach"],
        "statusBar.background": u["hair"],
        "statusBar.foreground": u["fg"],
        "statusBar.noFolderBackground": u["hoodie"],
        "statusBar.debuggingBackground": a["ginger"],
        "statusBar.debuggingForeground": u["ink"],
        "panel.background": u["sock"],
        "panel.border": u["hoodie"],
        "panelTitle.activeBorder": a["peach"],
        "input.background": u["ink"],
        "input.foreground": u["fg"],
        "input.border": u["cocoa"],
        "input.placeholderForeground": u["muted"],
        "dropdown.background": u["sock"],
        "dropdown.border": u["cocoa"],
        "quickInput.background": u["sock"],
        "button.background": u["hair"],
        "button.foreground": u["fg"],
        "button.hoverBackground": "#8A5C49",
        "badge.background": u["cocoa"],
        "badge.foreground": u["fg"],
        "scrollbarSlider.background": u["cocoa"] + "80",
        "scrollbarSlider.hoverBackground": u["hair"] + "99",
        "progressBar.background": a["peach"],
        "textLink.foreground": a["bone_blue"],
        "gitDecoration.modifiedResourceForeground": a["bone_blue"],
        "gitDecoration.untrackedResourceForeground": a["pill_green"],
        "gitDecoration.deletedResourceForeground": a["blush"],
        "terminal.foreground": u["fg"],
        "terminal.ansiBlack": u["ink"],
        "terminal.ansiRed": a["blush"],
        "terminal.ansiGreen": a["pill_green"],
        "terminal.ansiYellow": a["peach"],
        "terminal.ansiBlue": a["bone_blue"],
        "terminal.ansiMagenta": a["mauve"],
        "terminal.ansiCyan": a["denim"],
        "terminal.ansiWhite": u["fg"],
        "terminal.ansiBrightBlack": u["muted"],
        "terminal.ansiBrightRed": a["blush"],
        "terminal.ansiBrightGreen": a["pill_green"],
        "terminal.ansiBrightYellow": a["peach"],
        "terminal.ansiBrightBlue": a["bone_blue"],
        "terminal.ansiBrightMagenta": a["mauve"],
        "terminal.ansiBrightCyan": a["denim"],
        "terminal.ansiBrightWhite": "#FFF6F4",
    }

    def token(scopes, color, style=None):
        settings = {"foreground": color}
        if style:
            settings["fontStyle"] = style
        return {"scope": scopes, "settings": settings}

    tokens = [
        token(["comment", "punctuation.definition.comment"], s["comment"], "italic"),
        token(["keyword", "storage", "storage.type", "storage.modifier"], s["keyword"]),
        token(["keyword.operator", "punctuation"], u["fg_dim"]),
        token(["entity.name.function", "support.function"], s["function"]),
        token(["entity.name.type", "entity.name.class", "support.type", "support.class",
               "entity.other.inherited-class"], s["type"]),
        token(["string", "punctuation.definition.string"], s["string"]),
        token(["constant.numeric", "constant.language", "constant.other"], s["number"]),
        token(["variable", "meta.definition.variable"], u["fg"]),
        token(["variable.parameter"], u["fg"], "italic"),
        token(["entity.name.tag"], s["keyword"]),
        token(["entity.other.attribute-name"], s["type"]),
        token(["markup.heading"], s["function"], "bold"),
        token(["markup.inserted"], a["pill_green"]),
        token(["markup.deleted"], a["blush"]),
    ]
    semantic = {
        "function": s["function"], "method": s["function"],
        "class": s["type"], "struct": s["type"], "interface": s["type"],
        "enum": s["type"], "type": s["type"],
        "enumMember": s["number"], "variable": u["fg"], "property": u["fg"],
    }
    return {
        "name": NAME, "type": "dark", "semanticHighlighting": True,
        "colors": colors, "tokenColors": tokens, "semanticTokenColors": semantic,
    }


def vsix_manifest(targets, assets):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Id="{ID}" Version="{VERSION}" Language="en-US" Publisher="{PUBLISHER}" />
    <DisplayName>{NAME}</DisplayName>
    <Description xml:space="preserve">A chocolate-brown dark theme inspired by Mimi.</Description>
    <Categories>Themes</Categories>
  </Metadata>
  <Installation>{targets}</Installation>
  <Dependencies />
  <Assets>{assets}</Assets>
</PackageManifest>
"""


def content_types(extra):
    entries = "".join(
        f'<Default Extension="{ext}" ContentType="{kind}" />'
        for ext, kind in [("vsixmanifest", "text/xml"), *extra]
    )
    return ('<?xml version="1.0" encoding="utf-8"?>'
            f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">{entries}</Types>')


def write_zip(path, files):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)


def background_settings():
    """The package.json entries for the commands and settings in extension/."""
    return {
        "commands": [
            {"command": "mimiHoodie.applyBackground", "title": "Mimi: Apply Background"},
            {"command": "mimiHoodie.removeBackground", "title": "Mimi: Remove Background"},
        ],
        "configuration": {"title": NAME, "properties": {
            "mimiHoodie.background.enabled": {
                "type": "boolean", "default": True, "scope": "application",
                "description": "Show the background picture. This edits one of VS Code's stylesheets.",
            },
            "mimiHoodie.background.opacity": {
                "type": "number", "default": 0.1, "minimum": 0.02, "maximum": 0.4,
                "scope": "application", "description": "How strongly the picture shows.",
            },
        }},
    }


def build_vscode(s, out):
    package = {
        "name": ID, "displayName": NAME, "version": VERSION, "publisher": PUBLISHER,
        "description": "A chocolate-brown dark theme inspired by Mimi.",
        "engines": {"vscode": "^1.80.0"}, "categories": ["Themes"],
        "main": "./extension.js", "activationEvents": ["onStartupFinished"],
        "extensionKind": ["ui"],
        "scripts": {"vscode:uninstall": "node ./uninstall.js"},
        "contributes": {"themes": [
            {"label": NAME, "uiTheme": "vs-dark", "path": "./themes/mimi-hoodie-color-theme.json"}
        ], **background_settings()},
    }
    files = {
        "package.json": json.dumps(package, indent=2),
        "themes/mimi-hoodie-color-theme.json": json.dumps(vscode_theme(s), indent=2),
    }
    for name in ("extension.js", "background.js", "uninstall.js"):
        files[name] = (ROOT / "extension" / name).read_text(encoding="utf-8")
    files["bg.jpg"] = (ROOT / "bg.jpg").read_bytes()
    files["README.md"] = (ROOT / "README.md").read_text(encoding="utf-8")
    folder = out / "vscode"
    for name, content in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            (folder / name).write_bytes(content)
        else:
            (folder / name).write_text(content, encoding="utf-8")
    manifest = vsix_manifest(
        '<InstallationTarget Id="Microsoft.VisualStudio.Code" />',
        '<Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />',
    )
    write_zip(out / "dist" / f"{ID}-vscode.vsix", {
        "extension.vsixmanifest": manifest,
        "[Content_Types].xml": content_types([("json", "application/json"), ("js", "application/javascript"),
                                           ("jpg", "image/jpeg"), ("md", "text/markdown")]),
        **{f"extension/{name}": text for name, text in files.items()},
    })


# ---------------------------------------------------------------- Visual Studio

THEME_GUID = uuid.uuid5(uuid.NAMESPACE_DNS, ID)
DARK_GUID = "{1ded0138-47ce-435e-84ef-9ec1f439b749}"  # anything we skip falls back to Dark
CATEGORIES = {
    "Environment": "624ed9c3-bdfd-41fa-96c3-7c824ea32e3d",
    "Text Editor Text Manager Items": "58e96763-1d3b-4e05-b6ba-ff7115fd0b7b",
    "Text Editor Language Service Items": "e0187991-b458-4f7e-8ca9-42c9a573b56c",
    "Text Editor MEF Items": "75a05685-00a8-4ded-bae5-e7a50bfa929a",
}


def vs_colors(s):
    """category -> {color name: (background or None, foreground or None)}"""
    u, a = UI, ACCENTS
    environment = {
        "EnvironmentBackground": (u["ink"], None),
        "ToolWindowBackground": (u["sock"], None),
        "ToolWindowText": (u["fg"], None),
        "ToolWindowBorder": (u["hoodie"], None),
        "TitleBarActive": (u["ink"], None),
        "TitleBarActiveText": (u["fg"], None),
        "CommandShelfBackgroundGradientBegin": (u["ink"], None),
        "CommandShelfBackgroundGradientMiddle": (u["ink"], None),
        "CommandShelfBackgroundGradientEnd": (u["ink"], None),
        "CommandBarGradientBegin": (u["sock"], None),
        "CommandBarGradientMiddle": (u["sock"], None),
        "CommandBarGradientEnd": (u["sock"], None),
        "CommandBarMenuBackgroundGradientBegin": (u["sock"], None),
        "CommandBarMenuBackgroundGradientEnd": (u["sock"], None),
        "CommandBarTextActive": (u["fg"], None),
        "FileTabBackground": (u["sock"], None),
        "FileTabText": (u["fg_dim"], None),
        "StatusBarDefault": (u["hair"], u["fg"]),
        "StatusBarDebugging": (a["ginger"], u["ink"]),
    }

    def text(color):
        return (None, color)

    manager = {
        "Plain Text": (u["bg"], u["fg"]),
        "Selected Text": (u["cocoa"], None),
        "Inactive Selected Text": (u["hoodie"], None),
    }
    language = {
        "Comment": text(s["comment"]),
        "Keyword": text(s["keyword"]),
        "String": text(s["string"]),
        "Number": text(s["number"]),
        "Identifier": text(u["fg"]),
        "Operator": text(u["fg_dim"]),
    }
    mef = {
        "keyword - control": text(s["keyword"]),
        "method name": text(s["function"]),
        "extension method name": text(s["function"]),
        "class name": text(s["type"]),
        "record class name": text(s["type"]),
        "struct name": text(s["type"]),
        "interface name": text(s["type"]),
        "enum name": text(s["type"]),
        "delegate name": text(s["type"]),
        "string - verbatim": text(s["string"]),
        "constant name": text(s["number"]),
        "enum member name": text(s["number"]),
        "parameter name": text(u["fg"]),
        "local name": text(u["fg"]),
        "line number": text(u["muted"]),
    }
    return dict(zip(CATEGORIES, (environment, manager, language, mef)))


def rgba(color):
    return bytes.fromhex(color[1:]) + b"\xff"


def pkgdef_blob(category_guid, colors):
    """Binary layout Visual Studio expects: length, version 11, one category, its colors."""
    body = struct.pack("<ii", 11, 1) + uuid.UUID(category_guid).bytes_le
    body += struct.pack("<i", len(colors))
    for name, pair in colors.items():
        encoded = name.encode("utf-8")
        body += struct.pack("<i", len(encoded)) + encoded
        for color in pair:
            body += b"\x00" if color is None else b"\x01" + rgba(color)
    return struct.pack("<i", len(body) + 4) + body


def pkgdef(categories):
    key = f"$RootKey$\\Themes\\{{{THEME_GUID}}}"
    lines = [f"[{key}]", f'@="{NAME}"', f'"Name"="{NAME}"', f'"FallbackId"="{DARK_GUID}"', ""]
    for category, colors in categories.items():
        data = ",".join(f"{byte:02x}" for byte in pkgdef_blob(CATEGORIES[category], colors))
        lines += [f"[{key}\\{category}]", f'"Data"=hex:{data}', ""]
    return "\r\n".join(lines)


def vstheme(categories):
    """Readable XML version, for tweaking in the Color Theme Designer."""
    def part(tag, color):
        if color is None:
            return f'<{tag} Type="CT_INVALID" Source="00000000" />'
        return f'<{tag} Type="CT_RAW" Source="FF{color[1:]}" />'

    xml = ["<Themes>",
           f'  <Theme Name="{NAME}" GUID="{{{THEME_GUID}}}" BaseGUID="{DARK_GUID}" FallbackId="{DARK_GUID}">']
    for category, colors in categories.items():
        xml.append(f'    <Category Name="{category}" GUID="{{{CATEGORIES[category]}}}">')
        for name, (bg, fg) in colors.items():
            xml.append(f"      <Color Name={quoteattr(name)}>{part('Background', bg)}{part('Foreground', fg)}</Color>")
        xml.append("    </Category>")
    xml += ["  </Theme>", "</Themes>", ""]
    return "\n".join(xml)


def build_visual_studio(s, out):
    categories = vs_colors(s)
    folder = out / "visualstudio"
    folder.mkdir(parents=True, exist_ok=True)
    package = pkgdef(categories)
    (folder / "MimiHoodie.pkgdef").write_bytes(package.encode("utf-8"))
    (folder / "MimiHoodie.vstheme").write_text(vstheme(categories), encoding="utf-8")
    targets = "".join(
        f'<InstallationTarget Id="Microsoft.VisualStudio.{edition}" Version="[17.0,)">'
        "<ProductArchitecture>amd64</ProductArchitecture></InstallationTarget>"
        for edition in ("Community", "Pro", "Enterprise")
    )
    manifest = vsix_manifest(
        targets, '<Asset Type="Microsoft.VisualStudio.VsPackage" Path="MimiHoodie.pkgdef" />')
    write_zip(out / "dist" / f"{ID}-visualstudio.vsix", {
        "extension.vsixmanifest": manifest,
        "[Content_Types].xml": content_types([("pkgdef", "text/plain")]),
        "MimiHoodie.pkgdef": package,
    })


def build(syntax=SYNTAX, out=ROOT):
    s = resolve(syntax)
    (out / "dist").mkdir(parents=True, exist_ok=True)
    build_vscode(s, out)
    build_visual_studio(s, out)
    print("Contrast against the editor background (4.5 or higher reads comfortably):")
    for role in ROLES:
        print(f"  {role:9} {syntax[role]:11} {contrast(s[role], UI['bg']):.1f}")
    print(f"Built packages in {out / 'dist'}")


if __name__ == "__main__":
    build()
