#!/usr/bin/env python3

import sys
from pathlib import Path


def strip_comments(text):
    out = []
    i = 0
    quote = None
    while i < len(text):
        ch = text[i]
        if quote is not None:
            out.append(ch)
            if ch == "\\" and i + 1 < len(text):
                out.append(text[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "\"'":
            quote = ch
            out.append(ch)
            i += 1
            continue
        if ch == "/" and i + 1 < len(text) and text[i + 1] == "*":
            end = text.find("*/", i + 2)
            if end == -1:
                out.append(" ")
                break
            out.append(" ")
            i = end + 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def collapse_whitespace(text):
    out = []
    i = 0
    quote = None
    pending = False
    while i < len(text):
        ch = text[i]
        if quote is not None:
            out.append(ch)
            if ch == "\\" and i + 1 < len(text):
                out.append(text[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "\"'":
            if pending and out:
                out.append(" ")
            pending = False
            quote = ch
            out.append(ch)
            i += 1
            continue
        if ch.isspace():
            pending = True
            i += 1
            continue
        if pending and out:
            out.append(" ")
        pending = False
        out.append(ch)
        i += 1
    return "".join(out).strip()


def minify(path):
    text = path.read_text(encoding="utf-8")
    text = collapse_whitespace(strip_comments(text))
    path.write_text(text, encoding="utf-8")


def main():
    paths = [Path(arg) for arg in sys.argv[1:]]
    if not paths:
        print("usage: minify_css.py <file.css> [...]", file=sys.stderr)
        return 1
    for path in paths:
        minify(path)
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
