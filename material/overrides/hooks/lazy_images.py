"""Add loading="lazy" to every content image that doesn't set loading itself.

To load an image immediately (e.g. one at the very top of a page), write
{ loading=eager } after it in Markdown; this hook leaves it alone.
"""

import re

_IMG_WITHOUT_LOADING = re.compile(r"<img(?![^>]*\bloading=)")


def on_page_content(html, **kwargs):
    return _IMG_WITHOUT_LOADING.sub('<img loading="lazy"', html)
