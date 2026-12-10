#!/usr/bin/env python3
"""One-time migration of Jekyll posts (docs/_posts) into Zola content."""

import os
import re
import sys

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "_posts")
OUT = os.path.join(os.path.dirname(__file__), "..", "content")

# Files whose body contains Jinja/Tera looking code that must not be evaluated.
RAW_FILES = {
    ("linux", "2024-05-18-Ansible"),
    ("rust", "2025-05-30-zola"),
}

POST_URL = re.compile(r"\{%\s*post_url\s+(\S+?)\s*%\}")
RAW_MARKER = re.compile(r"^\s*\{%\s*(?:end)?raw\s*%\}\s*$", re.MULTILINE)


def split_front_matter(text):
    if not text.startswith("---"):
        return [], text
    lines = text.splitlines(keepends=True)
    if lines[0].strip() != "---":
        return [], text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "".join(lines[i + 1:])
    raise ValueError("unterminated front matter")


def get_title(fm_lines):
    for line in fm_lines:
        if line.startswith("title:"):
            value = line[len("title:"):].strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                return value
            value = value.replace("\\", "\\\\").replace('"', '\\"')
            return '"%s"' % value
    raise ValueError("no title")


def transform_body(body, category, stem):
    body = POST_URL.sub(lambda m: "@/%s.md" % m.group(1), body)
    if (category, stem) in RAW_FILES:
        body = RAW_MARKER.sub("", body)
        body = "{% raw %}\n" + body.rstrip("\n") + "\n{% endraw %}\n"
    return body


def main():
    if not os.path.isdir(SRC):
        sys.exit("source not found: %s" % SRC)

    sections = set()
    count = 0
    for category in sorted(os.listdir(SRC)):
        cat_dir = os.path.join(SRC, category)
        if not os.path.isdir(cat_dir):
            continue
        sections.add(category)
        out_dir = os.path.join(OUT, category)
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(cat_dir)):
            if not name.endswith(".markdown"):
                continue
            stem = name[:-len(".markdown")]
            with open(os.path.join(cat_dir, name), encoding="utf-8") as f:
                text = f.read()
            fm, body = split_front_matter(text)
            title = get_title(fm)
            body = transform_body(body, category, stem)
            fm_out = (
                "---\ntitle: %s\n"
                "taxonomies:\n"
                "  allposts:\n"
                "    - all\n"
                "---\n\n%s" % (title, body)
            )
            out = fm_out
            with open(os.path.join(out_dir, stem + ".md"), "w", encoding="utf-8") as f:
                f.write(out)
            count += 1

    for category in sorted(sections):
        index = (
            "+++\n"
            'title = "%s"\n'
            'sort_by = "date"\n'
            'template = "section.html"\n'
            'page_template = "post.html"\n'
            "+++\n" % category
        )
        with open(os.path.join(OUT, category, "_index.md"), "w", encoding="utf-8") as f:
            f.write(index)

    print("migrated %d posts in %d categories" % (count, len(sections)))

    leftovers = []
    for root, _dirs, files in os.walk(OUT):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            if ("{% raw %}" not in content) and ("{{" in content or "{%" in content):
                leftovers.append(path)
    if leftovers:
        print("WARNING: unescaped template syntax still present:")
        for path in leftovers:
            print("  " + os.path.relpath(path, OUT))


if __name__ == "__main__":
    main()
