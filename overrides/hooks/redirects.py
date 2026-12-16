"""Write redirect pages for moved URLs (no plugin dependency).

Map old page paths to new ones in mkdocs.yml under `extra: redirects:`,
both as docs-relative .md paths:

    extra:
      redirects:
        old/path.md: new/path.md

Each old URL gets a small HTML page with a meta refresh, a canonical link
and a JavaScript redirect that keeps the #anchor.
"""

import os
from html import escape

_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting...</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<script>var a=window.location.hash;window.location.replace("{url}"+a);</script>
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body>Moved to <a href="{url}">{url}</a>.</body>
</html>
"""


def _url(md, use_dir_urls):
    stem = md[:-3] if md.endswith(".md") else md
    if not use_dir_urls:
        return stem + ".html"
    if stem == "index" or stem.endswith("/index"):
        stem = stem[: -len("index")]
    else:
        stem += "/"
    return stem


def on_post_build(config, **kwargs):
    redirects = (config.get("extra") or {}).get("redirects") or {}
    use_dir = config.get("use_directory_urls", True)
    site_dir = config["site_dir"]
    for old, new in redirects.items():
        old_url = _url(old, use_dir)
        new_url = "/" + _url(new, use_dir)
        out = os.path.join(site_dir, old_url, "index.html") if use_dir else os.path.join(site_dir, old_url)
        if os.path.exists(out):
            raise RuntimeError(f"redirect source {old} collides with an existing page")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(_TEMPLATE.format(url=escape(new_url)))
