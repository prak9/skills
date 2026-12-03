#!/usr/bin/env python3
"""Bundle local assets + subsetted fonts into a single HTML file, and verify offline purity.

Subcommands:
  bundle  Inline local CSS/JS/images and subset + Base64-inline @font-face fonts.
  verify  Audit an HTML file for external URLs, relative asset leaks, or unbundled fonts.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import mimetypes
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ALWAYS_KEEP_CHARS = (
    "".join(chr(c) for c in range(0x20, 0x7F))
    + "，。！？；：、“”‘’（）【】《》〈〉—…·「」『』、％‰±×÷≈≠≤≥→←↑↓↔✓✗•§©®™℃°"
)

MIME_OVERRIDES = {
    ".svg": "image/svg+xml",
    ".webp": "image/webp",
    ".avif": "image/avif",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
    ".woff": "font/woff",
    ".ttf": "font/ttf",
    ".otf": "font/otf",
    ".ttc": "font/collection",
    ".js": "text/javascript",
    ".mjs": "text/javascript",
    ".css": "text/css",
}

RESOURCE_LINK_RELS = {
    "stylesheet",
    "icon",
    "shortcut",
    "apple-touch-icon",
    "preload",
    "modulepreload",
    "manifest",
}

FONT_EXTS = {".ttf", ".otf", ".woff", ".woff2", ".ttc"}

CSS_IMPORT_RE = re.compile(
    r"""@import\s+(?:url\(\s*(?P<u1>'[^']*'|"[^"]*"|[^)\s]+)\s*\)|(?P<u2>'[^']*'|"[^"]*"))[^;]*;""",
    re.IGNORECASE,
)
CSS_URL_RE = re.compile(r"""url\(\s*(?P<raw>'[^']*'|"[^"]*"|[^)]+?)\s*\)""", re.IGNORECASE)
FONT_FACE_RE = re.compile(r"@font-face\s*\{(?P<body>[^}]*)\}", re.IGNORECASE | re.DOTALL)


def guess_mime(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in MIME_OVERRIDES:
        return MIME_OVERRIDES[ext]
    guessed, _ = mimetypes.guess_type(str(path))
    return guessed or "application/octet-stream"


def to_data_uri(data: bytes, mime: str) -> str:
    encoded = base64.b64encode(data).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def strip_quotes(value: str) -> str:
    val = value.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
        return val[1:-1].strip()
    return val


def classify_ref(ref: str) -> str:
    val = ref.strip()
    if not val or val.startswith("#"):
        return "fragment"
    lower = val.lower()
    if lower.startswith("data:"):
        return "data"
    if lower.startswith(("mailto:", "tel:", "javascript:", "about:blank")):
        return "ignored_scheme"
    if lower.startswith(("http://", "https://", "//")):
        return "remote"
    if lower.startswith(("file://", "blob:")):
        return "forbidden_scheme"
    return "local"


class VisibleTextExtractor(HTMLParser):
    """Collect visible text and user-facing attributes for glyph subsetting."""

    IGNORED_TAGS = {"script", "style", "noscript", "template"}
    TEXT_ATTRS = {"alt", "title", "placeholder", "aria-label", "label"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._ignore_depth = 0
        self.chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in self.IGNORED_TAGS:
            self._ignore_depth += 1
            return
        for k, v in attrs:
            if k.lower() in self.TEXT_ATTRS and v:
                self.chunks.append(v)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in self.IGNORED_TAGS and self._ignore_depth > 0:
            self._ignore_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._ignore_depth == 0 and data:
            self.chunks.append(data)

    def charset_string(self) -> str:
        combined = ALWAYS_KEEP_CHARS + "".join(self.chunks)
        return "".join(sorted(set(combined)))


def detect_woff_flavor() -> str:
    try:
        import brotli  # noqa: F401
        return "woff2"
    except ImportError:
        return "woff"


def pick_ttc_font_number(path: Path, explicit_index: int | None) -> int:
    if explicit_index is not None:
        return explicit_index
    from fontTools.ttLib import TTCollection

    ttc = TTCollection(str(path))
    try:
        for idx, font in enumerate(ttc.fonts):
            names = [
                rec.toUnicode()
                for rec in font["name"].names
                if rec.nameID in (1, 4, 6)
            ]
            joined = " ".join(names).lower()
            if "sc" in joined.split() or "cjksc" in joined or "simplified" in joined:
                return idx
        return 0
    finally:
        ttc.close()


def subset_font_bytes(
    font_path: Path,
    text: str,
    ttc_index: int | None = None,
    subset: bool = True,
    max_raw_bytes: int = 524_288,
) -> tuple[bytes, str, str, dict]:
    """Return (bytes, mime, css_format, report_dict)."""
    raw_size = font_path.stat().st_size
    ext = font_path.suffix.lower()

    if not subset:
        if ext == ".ttc":
            raise ValueError(f"Cannot embed raw .ttc without subsetting: {font_path}")
        data = font_path.read_bytes()
        fmt = {
            ".woff2": "woff2",
            ".woff": "woff",
            ".ttf": "truetype",
            ".otf": "opentype",
        }.get(ext, "opentype")
        return data, guess_mime(font_path), fmt, {
            "path": str(font_path),
            "subsetted": False,
            "raw_bytes": raw_size,
            "embedded_bytes": len(data),
            "format": fmt,
        }

    try:
        from fontTools.subset import Options, Subsetter
        from fontTools.ttLib import TTFont
    except ImportError as exc:
        if raw_size <= max_raw_bytes and ext in {".woff2", ".woff", ".ttf", ".otf"}:
            data = font_path.read_bytes()
            fmt = {
                ".woff2": "woff2",
                ".woff": "woff",
                ".ttf": "truetype",
                ".otf": "opentype",
            }[ext]
            return data, guess_mime(font_path), fmt, {
                "path": str(font_path),
                "subsetted": False,
                "warning": "fontTools unavailable; embedded full small font",
                "raw_bytes": raw_size,
                "embedded_bytes": len(data),
                "format": fmt,
            }
        raise RuntimeError(
            f"fontTools is required to subset {font_path} ({raw_size} bytes > {max_raw_bytes})"
        ) from exc

    flavor = detect_woff_flavor()
    if ext == ".ttc":
        idx = pick_ttc_font_number(font_path, ttc_index)
        font = TTFont(str(font_path), fontNumber=idx)
    else:
        idx = None
        font = TTFont(str(font_path))

    try:
        options = Options()
        options.flavor = flavor
        options.layout_features = ["kern", "liga", "calt", "tnum"]
        options.name_IDs = [0, 1, 2, 3, 4, 6]
        options.notdef_outline = True
        subsetter = Subsetter(options=options)
        subsetter.populate(text=text)
        subsetter.subset(font)
        buf = io.BytesIO()
        font.save(buf)
        out = buf.getvalue()
    finally:
        font.close()

    mime = "font/woff2" if flavor == "woff2" else "font/woff"
    return out, mime, flavor, {
        "path": str(font_path),
        "ttc_index": idx,
        "subsetted": True,
        "glyph_chars_requested": len(text),
        "raw_bytes": raw_size,
        "embedded_bytes": len(out),
        "format": flavor,
    }


def resolve_local_path(ref: str, base_dir: Path) -> tuple[Path, int | None]:
    parts = urlsplit(ref)
    clean_path = unquote(parts.path)
    ttc_idx: int | None = None
    if parts.fragment and parts.fragment.isdigit():
        ttc_idx = int(parts.fragment)
    resolved = (base_dir / clean_path).resolve()
    if not resolved.is_file():
        raise FileNotFoundError(f"Asset not found: '{ref}' (resolved to {resolved})")
    return resolved, ttc_idx


def rewrite_css_urls(
    css_text: str,
    css_dir: Path,
    doc_charset: str,
    subset_fonts: bool,
    stats: dict,
) -> str:
    """Inline @import local stylesheets and rewrite local url(...) to data URIs."""

    def replace_import(match: re.Match) -> str:
        raw = match.group("u1") or match.group("u2") or ""
        target = strip_quotes(raw)
        kind = classify_ref(target)
        if kind != "local":
            return match.group(0)
        imported_path, _ = resolve_local_path(target, css_dir)
        imported_css = imported_path.read_text(encoding="utf-8")
        stats["inlined_stylesheets"] += 1
        return rewrite_css_urls(
            imported_css, imported_path.parent, doc_charset, subset_fonts, stats
        )

    css_text = CSS_IMPORT_RE.sub(replace_import, css_text)

    # First handle @font-face blocks specifically so format(...) matches subsetted flavor.
    def replace_font_face(match: re.Match) -> str:
        body = match.group("body")

        def replace_font_src(url_match: re.Match) -> str:
            target = strip_quotes(url_match.group("raw"))
            if classify_ref(target) != "local":
                return url_match.group(0)
            font_path, ttc_idx = resolve_local_path(target, css_dir)
            if font_path.suffix.lower() not in FONT_EXTS:
                data = font_path.read_bytes()
                uri = to_data_uri(data, guess_mime(font_path))
                stats["inlined_other"] += 1
                return f'url("{uri}")'
            data, mime, fmt, report = subset_font_bytes(
                font_path, doc_charset, ttc_index=ttc_idx, subset=subset_fonts
            )
            stats["fonts"].append(report)
            uri = to_data_uri(data, mime)
            return f'url("{uri}") format("{fmt}")'

        # Strip an existing trailing format(...) right after a local url(...) to avoid duplicate format()
        rewritten = re.sub(
            r"""url\(\s*(?P<raw>'[^']*'|"[^"]*"|[^)]+?)\s*\)(?:\s*format\(\s*(?:'[^']*'|"[^"]*"|[^)]+)\s*\))?""",
            replace_font_src,
            body,
            flags=re.IGNORECASE,
        )
        return f"@font-face {{{rewritten}}}"

    css_text = FONT_FACE_RE.sub(replace_font_face, css_text)

    def replace_generic_url(match: re.Match) -> str:
        target = strip_quotes(match.group("raw"))
        if classify_ref(target) != "local":
            return match.group(0)
        asset_path, ttc_idx = resolve_local_path(target, css_dir)
        if asset_path.suffix.lower() in FONT_EXTS:
            data, mime, _, report = subset_font_bytes(
                asset_path, doc_charset, ttc_index=ttc_idx, subset=subset_fonts
            )
            stats["fonts"].append(report)
            return f'url("{to_data_uri(data, mime)}")'
        data = asset_path.read_bytes()
        stats["inlined_images"] += 1
        return f'url("{to_data_uri(data, guess_mime(asset_path))}")'

    return CSS_URL_RE.sub(replace_generic_url, css_text)


def parse_srcset(value: str) -> list[tuple[str, str]]:
    """Parse HTML5 srcset into (url, descriptor) pairs without splitting data: commas."""
    pairs: list[tuple[str, str]] = []
    i, n = 0, len(value)
    while i < n:
        while i < n and (value[i].isspace() or value[i] == ","):
            i += 1
        if i >= n:
            break
        start = i
        while i < n and not value[i].isspace():
            i += 1
        url_tok = value[start:i]
        if url_tok.endswith(","):
            url_tok = url_tok[:-1]
            pairs.append((url_tok, ""))
            continue
        desc_start = i
        while i < n and value[i] != ",":
            i += 1
        desc = value[desc_start:i].strip()
        if i < n and value[i] == ",":
            i += 1
        pairs.append((url_tok, desc))
    return pairs


def rewrite_srcset(value: str, base_dir: Path, stats: dict) -> str:
    items = []
    for url_part, desc in parse_srcset(value):
        suffix = f" {desc}" if desc else ""
        if classify_ref(url_part) == "local":
            asset_path, _ = resolve_local_path(url_part, base_dir)
            uri = to_data_uri(asset_path.read_bytes(), guess_mime(asset_path))
            stats["inlined_images"] += 1
            items.append(f"{uri}{suffix}")
        else:
            items.append(f"{url_part}{suffix}")
    return ", ".join(items)


def parse_font_spec(spec: str) -> tuple[str, Path, int | None, str, str]:
    """Parse FAMILY=PATH[#TTC_INDEX][:WEIGHT[:STYLE]]."""
    if "=" not in spec:
        raise ValueError(f"Invalid --font spec '{spec}'; expected FAMILY=PATH[#INDEX][:WEIGHT[:STYLE]]")
    family, rest = spec.split("=", 1)
    family = family.strip()
    parts = rest.split(":")
    raw_path = parts[0].strip()
    weight = parts[1].strip() if len(parts) >= 2 and parts[1].strip() else "400"
    style = parts[2].strip() if len(parts) >= 3 and parts[2].strip() else "normal"
    ttc_idx: int | None = None
    if "#" in raw_path:
        raw_path, frag = raw_path.rsplit("#", 1)
        if not frag.isdigit():
            raise ValueError(f"Invalid TTC index '#{frag}' in --font '{spec}'")
        ttc_idx = int(frag)
    path = Path(raw_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Font file not found: {path}")
    return family, path, ttc_idx, weight, style


def bundle_html(
    html_text: str,
    base_dir: Path,
    font_specs: list[str],
    subset_fonts: bool = True,
) -> tuple[str, dict]:
    extractor = VisibleTextExtractor()
    extractor.feed(html_text)
    doc_charset = extractor.charset_string()

    stats: dict = {
        "inlined_stylesheets": 0,
        "inlined_scripts": 0,
        "inlined_images": 0,
        "inlined_other": 0,
        "fonts": [],
    }

    # 1. Inline <link rel="stylesheet" href="..."> -> <style>...</style>
    link_tag_re = re.compile(r"<link\b[^>]*>", re.IGNORECASE)
    attr_re = re.compile(
        r"""([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))"""
    )

    def parse_attrs(tag_html: str) -> dict[str, str]:
        out: dict[str, str] = {}
        for m in attr_re.finditer(tag_html):
            val = m.group(2) if m.group(2) is not None else (m.group(3) if m.group(3) is not None else m.group(4) or "")
            out[m.group(1).lower()] = val
        return out

    def replace_link_tag(match: re.Match) -> str:
        tag_html = match.group(0)
        attrs = parse_attrs(tag_html)
        rels = {r.lower() for r in attrs.get("rel", "").split()}
        href = attrs.get("href", "")
        if not href or classify_ref(href) != "local":
            return tag_html
        if "stylesheet" in rels:
            css_path, _ = resolve_local_path(href, base_dir)
            css_raw = css_path.read_text(encoding="utf-8")
            rewritten = rewrite_css_urls(
                css_raw, css_path.parent, doc_charset, subset_fonts, stats
            )
            media = f' media="{attrs["media"]}"' if "media" in attrs else ""
            stats["inlined_stylesheets"] += 1
            return f"<style{media}>\n{rewritten}\n</style>"
        if rels & {"icon", "shortcut", "apple-touch-icon"}:
            icon_path, _ = resolve_local_path(href, base_dir)
            uri = to_data_uri(icon_path.read_bytes(), guess_mime(icon_path))
            stats["inlined_images"] += 1
            return re.sub(
                r"""(\bhref\s*=\s*)(?:"[^"]*"|'[^']*'|[^\s>]+)""",
                lambda m: f'{m.group(1)}"{uri}"',
                tag_html,
                count=1,
                flags=re.IGNORECASE,
            )
        return tag_html

    html_text = link_tag_re.sub(replace_link_tag, html_text)

    # 2. Rewrite inline <style>...</style> url(...) & @font-face
    style_block_re = re.compile(
        r"(<style\b[^>]*>)(.*?)(</style>)", re.IGNORECASE | re.DOTALL
    )
    html_text = style_block_re.sub(
        lambda m: (
            m.group(1)
            + rewrite_css_urls(m.group(2), base_dir, doc_charset, subset_fonts, stats)
            + m.group(3)
        ),
        html_text,
    )

    # 3. Inline external <script src="..."></script>
    script_tag_re = re.compile(
        r"(<script\b[^>]*?)\s*\bsrc\s*=\s*(?:\"([^\"]*)\"|'([^']*)')([^>]*>)\s*(</script>)",
        re.IGNORECASE | re.DOTALL,
    )

    def replace_script_tag(match: re.Match) -> str:
        prefix, s1, s2, suffix, closing = match.groups()
        src = s1 if s1 is not None else (s2 or "")
        if classify_ref(src) != "local":
            return match.group(0)
        js_path, _ = resolve_local_path(src, base_dir)
        js_bytes = js_path.read_bytes()
        js_text = js_bytes.decode("utf-8")
        stats["inlined_scripts"] += 1
        if re.search(r"</script", js_text, re.IGNORECASE):
            uri = to_data_uri(js_bytes, "text/javascript")
            return f'{prefix} src="{uri}"{suffix}{closing}'
        return f"{prefix}{suffix}\n{js_text}\n{closing}"

    html_text = script_tag_re.sub(replace_script_tag, html_text)

    # 4. Rewrite local src / poster / data / href (on SVG image) / srcset / style="" outside <script>/<style>
    protected_re = re.compile(
        r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)",
        re.IGNORECASE | re.DOTALL,
    )

    tag_re = re.compile(r"<([a-zA-Z][a-zA-Z0-9:-]*)\b([^>]*)>", re.DOTALL)

    def rewrite_element_tag(match: re.Match) -> str:
        tag_name = match.group(1)
        t = tag_name.lower()
        rest = match.group(2)

        def sub_attr(attr_name: str, text: str) -> str:
            pat = re.compile(
                rf"""(\b{ re.escape(attr_name) }\s*=\s*)(?:"([^"]*)"|'([^']*)')""",
                re.IGNORECASE,
            )

            def _rep(m: re.Match) -> str:
                val = m.group(2) if m.group(2) is not None else (m.group(3) or "")
                if attr_name == "srcset":
                    return f'{m.group(1)}"{rewrite_srcset(val, base_dir, stats)}"'
                if attr_name == "style":
                    rewritten = rewrite_css_urls(
                        val, base_dir, doc_charset, subset_fonts, stats
                    )
                    escaped = rewritten.replace('"', "'")
                    return f'{m.group(1)}"{escaped}"'
                if classify_ref(val) != "local":
                    return m.group(0)
                asset_path, _ = resolve_local_path(val, base_dir)
                uri = to_data_uri(asset_path.read_bytes(), guess_mime(asset_path))
                stats["inlined_images"] += 1
                return f'{m.group(1)}"{uri}"'

            return pat.sub(_rep, text)

        if t in {"img", "source", "video", "audio", "track", "embed"}:
            rest = sub_attr("src", rest)
        if t in {"img", "source"}:
            rest = sub_attr("srcset", rest)
        if t == "video":
            rest = sub_attr("poster", rest)
        if t == "object":
            rest = sub_attr("data", rest)
        if t in {"image", "feimage"}:
            rest = sub_attr("href", rest)
            rest = sub_attr("xlink:href", rest)
        if "style=" in rest.lower():
            rest = sub_attr("style", rest)
        return f"<{tag_name}{rest}>"

    chunks = protected_re.split(html_text)
    for i in range(0, len(chunks), 2):
        chunks[i] = tag_re.sub(rewrite_element_tag, chunks[i])
    html_text = "".join(chunks)

    # 5. Inject explicit --font specs into <head>
    if font_specs:
        rules = []
        for spec in font_specs:
            family, fpath, ttc_idx, weight, fstyle = parse_font_spec(spec)
            data, mime, fmt, report = subset_font_bytes(
                fpath, doc_charset, ttc_index=ttc_idx, subset=subset_fonts
            )
            report["family"] = family
            report["weight"] = weight
            report["style"] = fstyle
            stats["fonts"].append(report)
            uri = to_data_uri(data, mime)
            rules.append(
                f'@font-face {{\n'
                f'  font-family: "{family}";\n'
                f'  src: url("{uri}") format("{fmt}");\n'
                f'  font-weight: {weight};\n'
                f'  font-style: {fstyle};\n'
                f'  font-display: block;\n'
                f'}}'
            )
        injected = '<style data-self-contained-fonts="true">\n' + "\n".join(rules) + "\n</style>\n"
        if re.search(r"</head>", html_text, re.IGNORECASE):
            html_text = re.sub(
                r"</head>", lambda m: injected + m.group(0), html_text, count=1, flags=re.IGNORECASE
            )
        else:
            html_text = injected + html_text

    stats["output_bytes"] = len(html_text.encode("utf-8"))
    stats["visible_unique_chars"] = len(doc_charset)
    return html_text, stats


class SelfContainedVerifier(HTMLParser):
    """Audit HTML for external or relative runtime asset dependencies."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.leaks: list[dict] = []
        self._in_style = False
        self._style_line = 1
        self._style_chunks: list[str] = []
        self.embedded_font_faces = 0
        self.unbundled_font_faces = 0

    def _record_leak(self, kind: str, location: str, ref: str, line: int) -> None:
        self.leaks.append({
            "kind": kind,
            "location": location,
            "ref": ref[:180],
            "line": line,
        })

    def _check_ref(self, location: str, ref: str, line: int) -> None:
        cls = classify_ref(ref)
        if cls in {"remote", "local", "forbidden_scheme"}:
            self._record_leak(f"{cls}_asset", location, ref, line)

    def _check_css(self, css_text: str, location: str, line: int) -> None:
        for m in CSS_IMPORT_RE.finditer(css_text):
            raw = strip_quotes(m.group("u1") or m.group("u2") or "")
            if classify_ref(raw) != "data":
                self._record_leak("css_import", location, raw, line)

        for fm in FONT_FACE_RE.finditer(css_text):
            body = fm.group("body")
            urls = [strip_quotes(u.group("raw")) for u in CSS_URL_RE.finditer(body)]
            if urls and all(classify_ref(u) == "data" for u in urls):
                self.embedded_font_faces += 1
            elif urls:
                self.unbundled_font_faces += 1

        for um in CSS_URL_RE.finditer(css_text):
            target = strip_quotes(um.group("raw"))
            cls = classify_ref(target)
            if cls in {"remote", "local", "forbidden_scheme"}:
                self._record_leak(f"css_{cls}_url", location, target, line)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        line, _ = self.getpos()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t == "style":
            self._in_style = True
            self._style_line = line
            self._style_chunks = []

        if "style" in attr_map and attr_map["style"]:
            self._check_css(attr_map["style"], f"<{t} style>", line)

        if t == "link":
            rels = {r.lower() for r in attr_map.get("rel", "").split()}
            if rels & RESOURCE_LINK_RELS and "href" in attr_map:
                self._check_ref(f'<link rel="{attr_map.get("rel", "")}">', attr_map["href"], line)
        elif t in {"img", "script", "video", "audio", "source", "track", "embed", "iframe"}:
            if "src" in attr_map:
                self._check_ref(f"<{t} src>", attr_map["src"], line)
            if t == "video" and "poster" in attr_map:
                self._check_ref("<video poster>", attr_map["poster"], line)
            if t in {"img", "source"} and "srcset" in attr_map:
                for url_part, _ in parse_srcset(attr_map["srcset"]):
                    self._check_ref(f"<{t} srcset>", url_part, line)
        elif t == "object" and "data" in attr_map:
            self._check_ref("<object data>", attr_map["data"], line)
        elif t in {"image", "feimage", "use"}:
            for attr_name in ("href", "xlink:href"):
                if attr_name in attr_map:
                    self._check_ref(f"<{t} {attr_name}>", attr_map[attr_name], line)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "style" and self._in_style:
            self._in_style = False
            self._check_css("".join(self._style_chunks), "<style>", self._style_line)
            self._style_chunks = []

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self._style_chunks.append(data)


def verify_html(html_text: str, require_embedded_fonts: bool = False) -> dict:
    verifier = SelfContainedVerifier()
    verifier.feed(html_text)
    leaks = list(verifier.leaks)
    if require_embedded_fonts and verifier.embedded_font_faces == 0:
        leaks.append({
            "kind": "missing_embedded_fonts",
            "location": "<head>",
            "ref": "No @font-face with data: URI found while --require-embedded-fonts is set",
            "line": 1,
        })
    status = "pass" if not leaks else "fail"
    return {
        "status": status,
        "bytes": len(html_text.encode("utf-8")),
        "embedded_font_faces": verifier.embedded_font_faces,
        "unbundled_font_faces": verifier.unbundled_font_faces,
        "leak_count": len(leaks),
        "leaks": leaks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Bundle subsetted fonts & local assets into self-contained HTML, or verify offline purity."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_bundle = sub.add_parser("bundle", help="Bundle HTML into a single self-contained HTML file")
    p_bundle.add_argument("input", help="Input HTML file path (or '-' for stdin)")
    p_bundle.add_argument("-o", "--output", required=True, help="Output self-contained HTML path")
    p_bundle.add_argument(
        "--base-dir",
        help="Base directory for resolving relative assets (defaults to input file's parent or CWD)",
    )
    p_bundle.add_argument(
        "--font",
        action="append",
        default=[],
        metavar="FAMILY=PATH[#TTC_IDX][:WEIGHT[:STYLE]]",
        help="Subset and inject an explicit @font-face rule into <head> (repeatable)",
    )
    p_bundle.add_argument(
        "--no-subset-fonts",
        action="store_true",
        help="Embed full font files instead of subsetting to document characters",
    )
    p_bundle.add_argument(
        "--verify",
        action="store_true",
        default=True,
        help="Run self-containment verification immediately after bundling (default: true)",
    )
    p_bundle.add_argument(
        "--no-verify",
        dest="verify",
        action="store_false",
        help="Skip post-bundle verification",
    )

    p_verify = sub.add_parser("verify", help="Verify an HTML file has zero external or local asset leaks")
    p_verify.add_argument("input", help="HTML file path to audit (or '-' for stdin)")
    p_verify.add_argument(
        "--require-embedded-fonts",
        action="store_true",
        help="Fail verification if the HTML has no embedded data: @font-face declarations",
    )

    args = parser.parse_args(argv)

    if args.cmd == "bundle":
        if args.input == "-":
            raw_html = sys.stdin.read()
            base_dir = Path(args.base_dir).resolve() if args.base_dir else Path.cwd()
        else:
            in_path = Path(args.input).resolve()
            raw_html = in_path.read_text(encoding="utf-8")
            base_dir = Path(args.base_dir).resolve() if args.base_dir else in_path.parent

        bundled, stats = bundle_html(
            raw_html,
            base_dir=base_dir,
            font_specs=args.font,
            subset_fonts=not args.no_subset_fonts,
        )
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(bundled, encoding="utf-8")

        report: dict = {"status": "ok", "output": str(out_path), "bundle": stats}
        exit_code = 0
        if args.verify:
            v = verify_html(bundled, require_embedded_fonts=bool(args.font))
            report["verification"] = v
            if v["status"] != "pass":
                report["status"] = "verification_failed"
                exit_code = 1
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return exit_code

    if args.input == "-":
        html_text = sys.stdin.read()
    else:
        html_text = Path(args.input).read_text(encoding="utf-8")
    result = verify_html(html_text, require_embedded_fonts=args.require_embedded_fonts)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
