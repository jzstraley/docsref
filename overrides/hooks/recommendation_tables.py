"""Mark guideline recommendation tables so custom.css can size their columns.

A table whose header has both a "COR" and an "LOE" column gets
data-table="recommendations", and those two columns get data-col="grade".
(An attribute, not a class: Material only styles tables without a class.)
"""

import re

_TABLE = re.compile(r"<table>.*?</table>", re.DOTALL)
_ROW = re.compile(r"<tr>.*?</tr>", re.DOTALL)
_CELL = re.compile(r"<(t[hd])\b([^>]*)>(.*?)</\1>", re.DOTALL)


def _mark(match):
    table = match.group(0)
    head = _ROW.search(table)
    names = [cell[2].strip() for cell in _CELL.findall(head.group(0))] if head else []
    if "COR" not in names or "LOE" not in names:
        return table
    grades = {names.index("COR"), names.index("LOE")}

    def mark_row(row):
        column = iter(range(len(names) + 1))
        return _CELL.sub(
            lambda c: "<%s%s%s>%s</%s>" % (
                c[1], c[2], ' data-col="grade"' if next(column, None) in grades else "", c[3], c[1]),
            row.group(0))

    return _ROW.sub(mark_row, table).replace("<table>", '<table data-table="recommendations">', 1)


def on_page_content(html, **kwargs):
    return _TABLE.sub(_mark, html)
