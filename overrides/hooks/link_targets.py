"""Make `{:target="_blank"}` work on reference-style link definitions.

attr_list only applies to inline links, so a definition such as
    [12]: https://pubmed.ncbi.nlm.nih.gov/10938172/{:target="_blank"}
renders with the attribute text glued onto the URL. This strips it back
off and adds a real target="_blank" (plus rel="noopener").

Bare URLs in footnotes ([^3]: https://...{:target="_blank"}) are rewritten
into inline links first, which attr_list does handle.
"""

import re

_SUFFIX = re.compile(
    r'href="([^"]*?)\{:\s*target=(?:&quot;|")_blank(?:&quot;|")\s*\}"'
)

_FOOTNOTE_URL = re.compile(
    r'^(\[\^[^\]]+\]:[ \t]*)(https?://\S+?)\{:\s*target="_blank"\s*\}',
    re.MULTILINE,
)


def on_page_markdown(markdown, **kwargs):
    return _FOOTNOTE_URL.sub(r'\1[\2](\2){:target="_blank"}', markdown)


def on_page_content(html, **kwargs):
    return _SUFFIX.sub(r'href="\1" target="_blank" rel="noopener"', html)
