"""Which Mimi color paints which kind of code. Both themes are built from this."""

# Each value is a color name from ACCENTS in palette.py.
# See preview/swatches.png for what they look like, then run: python build.py
SYNTAX = {
    "comment": "fur",
    "keyword": "blush",       # if, return, class, public
    "function": "peach",      # function and method names
    "type": "bone_blue",      # classes, structs, interfaces, enums
    "string": "pill_green",
    "number": "mauve",        # numbers and constants
}
