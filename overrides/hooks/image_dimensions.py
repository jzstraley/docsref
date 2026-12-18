"""Give every local content image its intrinsic width and height.

Without them the browser cannot reserve space before the file arrives, so the
page jumps as figures load (layout shift). Material's CSS (max-width: 100%;
height: auto) keeps images responsive; the attributes only supply the aspect
ratio, so nothing changes in how images look.

- SVG: width/height from the root <svg>; if it has only a viewBox, an
  aspect-ratio style is added instead (the image keeps filling the column).
- PNG, JPEG, GIF, WebP: read from the file header, no extra dependency.
- An image that sets only width (or only height) gets the other one scaled
  to match; one that sets both, and remote images, are left alone.
"""

import os
import re
import struct
from urllib.parse import unquote, urljoin, urlsplit

_IMG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
_SRC = re.compile(r"""\ssrc=(["'])(.*?)\1""", re.IGNORECASE)
_WIDTH = re.compile(r"""\swidth=["']?([0-9.]+)["']?(?=[\s>/])""", re.IGNORECASE)
_HEIGHT = re.compile(r"""\sheight=["']?([0-9.]+)["']?(?=[\s>/])""", re.IGNORECASE)
_ANY_SIZE = re.compile(r"\s(?:width|height)=", re.IGNORECASE)
_SVG_ROOT = re.compile(r"<svg\b[^>]*>", re.IGNORECASE | re.DOTALL)
_NUMBER = r"""\s*=\s*["']\s*([0-9.]+)\s*(?:px)?\s*["']"""

_cache = {}


def _svg_attr(tag, name):
    match = re.search(r"\s" + name + _NUMBER, tag)
    return float(match.group(1)) if match else None


def _svg_size(data):
    match = _SVG_ROOT.search(data.decode("utf-8", "ignore"))
    if not match:
        return None
    tag = match.group(0)
    width, height = _svg_attr(tag, "width"), _svg_attr(tag, "height")
    if width and height:
        return ("size", width, height)
    box = re.search(r"""\sviewBox\s*=\s*["']([^"']+)["']""", tag)
    if box:
        parts = box.group(1).replace(",", " ").split()
        if len(parts) == 4 and float(parts[2]) > 0 and float(parts[3]) > 0:
            return ("ratio", float(parts[2]), float(parts[3]))
    return None


def _jpeg_size(data):
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return None


def _raster_size(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", data[6:10])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8 ":
            width, height = struct.unpack("<HH", data[26:30])
            return width & 0x3FFF, height & 0x3FFF
        if chunk == b"VP8L":
            bits = struct.unpack("<I", data[21:25])[0]
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
        if chunk == b"VP8X":
            width = int.from_bytes(data[24:27], "little") + 1
            height = int.from_bytes(data[27:30], "little") + 1
            return width, height
        return None
    if data[:2] == b"\xff\xd8":
        return _jpeg_size(data)
    return None


def _measure(path):
    if path in _cache:
        return _cache[path]
    result = None
    try:
        if path.lower().endswith(".svg"):
            with open(path, "rb") as f:
                result = _svg_size(f.read(8192))
        else:
            with open(path, "rb") as f:
                size = _raster_size(f.read(65536))
            if size and size[0] and size[1]:
                result = ("size", size[0], size[1])
    except (OSError, ValueError, struct.error):
        result = None
    _cache[path] = result
    return result


def _local_path(src, page, docs_dir):
    parts = urlsplit(src)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    url = urljoin("/" + page.url, parts.path)
    path = os.path.normpath(os.path.join(docs_dir, unquote(url).lstrip("/")))
    if not path.startswith(os.path.normpath(docs_dir) + os.sep):
        return None
    return path if os.path.isfile(path) else None


def _fmt(value):
    return str(int(round(value)))


def on_page_content(html, page, config, **kwargs):
    docs_dir = config["docs_dir"]

    def add_size(match):
        tag = match.group(0)
        set_width, set_height = _WIDTH.search(tag), _HEIGHT.search(tag)
        if set_width and set_height:
            return tag
        src = _SRC.search(tag)
        path = src and _local_path(src.group(2), page, docs_dir)
        size = path and _measure(path)
        if not size:
            return tag
        kind, width, height = size
        if set_width:
            extra = ' height="%s"' % _fmt(float(set_width.group(1)) * height / width)
        elif set_height:
            extra = ' width="%s"' % _fmt(float(set_height.group(1)) * width / height)
        elif _ANY_SIZE.search(tag):
            return tag  # a size that is not plain pixels, e.g. width="50%"
        elif kind == "size":
            extra = ' width="%s" height="%s"' % (_fmt(width), _fmt(height))
        else:
            if re.search(r"\sstyle=", tag, re.IGNORECASE):
                return tag
            extra = ' style="aspect-ratio: %s / %s"' % (_fmt(width), _fmt(height))
        return tag[:4] + extra + tag[4:]

    return _IMG.sub(add_size, html)
