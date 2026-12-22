"""Let nested lists be written with 2- or 3-space indents.

Python-Markdown only nests a list item that is indented by 4 spaces; anything
less is silently flattened into the parent list. This hook re-indents list
items (and whatever belongs to them) to 4 spaces per level before the page is
parsed, so the source files can use either style, or both on the same page.

It also drops blank lines between two items of a nested list: with those,
Python-Markdown runs later items together into one line ("Insomnia - Oxazepam").
"""

import re

_ITEM = re.compile(r"(?:[-*+]|\d+[.)])\s+\S")
_CONTAINER = re.compile(r"(?:!!!|\?\?\?\+?|===[!+]?)\s")
_FENCE = re.compile(r"(`{3,}|~{3,})")


def renest(markdown):
    out = []
    stack = []  # open list items and admonitions/tabs: (old indent, new indent, is_item)
    fence = None  # (marker, indent shift) while inside a fenced code block
    after_blank = True
    after_item = False  # the last non-blank line was a list item

    for line in markdown.split("\n"):
        text = line.lstrip(" ")
        indent = len(line) - len(text)

        if fence:
            shift = fence[1]
            if text:
                line = " " * max(0, indent + shift) + text
            if text.startswith(fence[0]) and not text.strip(fence[0][0] + " "):
                fence = None
            out.append(line)
            continue

        if not text.strip():
            out.append(line)
            after_blank = True
            continue

        is_item = bool(_ITEM.match(text))
        is_container = bool(_CONTAINER.match(text))

        if is_item:
            while stack and (stack[-1][0] > indent or (stack[-1][0] == indent and not stack[-1][2])):
                stack.pop()
        elif is_container or after_blank:
            while stack and stack[-1][0] >= indent:
                stack.pop()

        if stack and is_item and stack[-1][0] == indent:
            new = stack.pop()[1]  # sibling
        elif stack and stack[-1][0] < indent:
            old_parent, new_parent, _ = stack[-1]
            # Items and containers start the next level; other content keeps
            # any extra indent it has (e.g. an indented code block).
            step = 4 if is_item or is_container else max(4, indent - old_parent)
            new = new_parent + step
        elif is_item:
            new = indent // 4 * 4
        else:
            new = indent

        if is_item or is_container:
            stack.append((indent, new, is_item))
        match = _FENCE.match(text)
        if match:
            fence = (match.group(1), new - indent)

        if is_item and after_item and after_blank and new > 0:
            while out and not out[-1].strip():
                out.pop()
        out.append(" " * new + text)
        after_blank = False
        after_item = is_item

    return "\n".join(out)


def on_page_markdown(markdown, **kwargs):
    return renest(markdown)
