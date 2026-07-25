"""Minimal YAML reader for the subset used by this blueprint.

Why this exists: the FRC AI Agent tooling must run on a school laptop with a bare
Python install -- no ``pip install``, no network, no admin rights. If PyYAML is
available we use it; otherwise this module parses the specific YAML subset used by
the source metadata cards (``templates/SOURCE_METADATA.template.yaml``) and by
knowledge-base front-matter (``templates/KB_ARTICLE.template.md``).

Supported subset:
  key: value                    scalars (int, float, bool, null, string)
  key: "quoted value"           single or double quoted
  key: [a, b, c]                inline (flow) lists
  key:                          nested block mapping
    child: value
  key:                          block list
    - item
    - item
  key: >                        folded block scalar
    text continues
  key: |                        literal block scalar
  # comment                     full-line and trailing comments

NOT supported (deliberately): anchors, aliases, multiple documents, complex keys,
nested flow collections, tags. If you need those, install PyYAML -- the loader
below will pick it up automatically.
"""

from __future__ import annotations

import re
from typing import Any

try:  # pragma: no cover - environment dependent
    import yaml as _pyyaml
except ImportError:  # pragma: no cover
    _pyyaml = None


class YamlLiteError(ValueError):
    """Raised when the input is outside the supported subset or malformed."""


_TRUE = {"true", "yes", "on"}
_FALSE = {"false", "no", "off"}
# YAML nulls are the empty value, "null", and "~" only. Bare "none" is a STRING -- and it
# matters here, because `mentor_gate: none` is the most common front-matter value in the
# whole knowledge base. Parsing it as null makes every ungated article fail validation.
_NULL = {"", "null", "~"}


def load(text: str) -> Any:
    """Parse *text* into Python objects, preferring PyYAML when installed."""
    if _pyyaml is not None:
        return _pyyaml.safe_load(text)
    return _parse(text)


def using_pyyaml() -> bool:
    """True when the richer PyYAML parser is being used."""
    return _pyyaml is not None


# --------------------------------------------------------------------------- #
# scalar handling
# --------------------------------------------------------------------------- #

def _strip_comment(raw: str) -> str:
    """Remove a trailing ``# comment``, respecting quoted strings."""
    out = []
    quote = None
    i = 0
    while i < len(raw):
        ch = raw[i]
        if quote:
            out.append(ch)
            if ch == "\\" and i + 1 < len(raw):
                out.append(raw[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            out.append(ch)
        elif ch == "#" and (i == 0 or raw[i - 1] in " \t"):
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out).rstrip()


_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_INT_RE = re.compile(r"^[+-]?\d+$")
_FLOAT_RE = re.compile(r"^[+-]?(\d+\.\d*|\.\d+)$")


def _scalar(raw: str) -> Any:
    """Convert a scalar token to a Python value."""
    s = raw.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    low = s.lower()
    if low in _NULL:
        return None
    if low in _TRUE:
        return True
    if low in _FALSE:
        return False
    if _DATE_RE.match(s):
        # Dates stay strings: every consumer here compares or prints them as text,
        # and a date object would only complicate JSON serialisation of the index.
        return s
    if _INT_RE.match(s):
        return int(s)
    if _FLOAT_RE.match(s):
        return float(s)
    return s


def _flow_list(raw: str) -> list:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items, buf, quote = [], [], None
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == ",":
            items.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    items.append("".join(buf))
    return [_scalar(x) for x in items if x.strip() != ""]


# --------------------------------------------------------------------------- #
# line model
# --------------------------------------------------------------------------- #

class _Line:
    __slots__ = ("indent", "text", "lineno")

    def __init__(self, indent: int, text: str, lineno: int) -> None:
        self.indent = indent
        self.text = text
        self.lineno = lineno

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"_Line({self.indent}, {self.text!r}, line {self.lineno})"


def _tokenize(text: str) -> list[_Line]:
    lines: list[_Line] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise YamlLiteError(f"line {lineno}: tabs are not valid YAML indentation")
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped in ("---", "..."):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        lines.append(_Line(indent, raw.rstrip(), lineno))
    return lines


def _parse(text: str) -> Any:
    lines = _tokenize(text)
    if not lines:
        return {}
    value, consumed = _parse_block(lines, 0, lines[0].indent, text.splitlines())
    if consumed != len(lines):
        raise YamlLiteError(
            f"line {lines[consumed].lineno}: unexpected indentation"
        )
    return value


def _parse_block(
    lines: list[_Line], start: int, indent: int, rawlines: list[str]
) -> tuple[Any, int]:
    """Parse a mapping or list at *indent*, returning (value, next_index)."""
    if lines[start].text.strip().startswith("- "):
        return _parse_list(lines, start, indent, rawlines)
    if lines[start].text.strip() == "-":
        return _parse_list(lines, start, indent, rawlines)
    return _parse_map(lines, start, indent, rawlines)


def _parse_map(
    lines: list[_Line], start: int, indent: int, rawlines: list[str]
) -> tuple[dict, int]:
    result: dict[str, Any] = {}
    i = start
    while i < len(lines):
        line = lines[i]
        if line.indent < indent:
            break
        if line.indent > indent:
            raise YamlLiteError(f"line {line.lineno}: unexpected indentation")
        body = _strip_comment(line.text.strip())
        if not body:
            i += 1
            continue
        if ":" not in body:
            raise YamlLiteError(
                f"line {line.lineno}: expected 'key: value', got {body!r}"
            )
        key, _, rest = body.partition(":")
        key = key.strip().strip("\"'")
        rest = rest.strip()

        if rest in (">", "|", ">-", "|-", ">+", "|+"):
            block, i = _read_block_scalar(lines, i, indent, rawlines, rest[0])
            result[key] = block
            continue
        if rest.startswith("[") and rest.endswith("]"):
            result[key] = _flow_list(rest)
            i += 1
            continue
        if rest:
            result[key] = _scalar(rest)
            i += 1
            continue

        # Empty value: either a nested block or an explicit null.
        j = i + 1
        if j < len(lines) and lines[j].indent > indent:
            child, i = _parse_block(lines, j, lines[j].indent, rawlines)
            result[key] = child
        else:
            result[key] = None
            i = j
    return result, i


def _parse_list(
    lines: list[_Line], start: int, indent: int, rawlines: list[str]
) -> tuple[list, int]:
    items: list[Any] = []
    i = start
    while i < len(lines):
        line = lines[i]
        if line.indent < indent:
            break
        if line.indent > indent:
            raise YamlLiteError(f"line {line.lineno}: unexpected indentation in list")
        body = line.text.strip()
        if not body.startswith("-"):
            break
        rest = _strip_comment(body[1:].strip())

        if not rest:
            j = i + 1
            if j < len(lines) and lines[j].indent > indent:
                child, i = _parse_block(lines, j, lines[j].indent, rawlines)
                items.append(child)
            else:
                items.append(None)
                i = j
            continue

        if ":" in rest and not rest.startswith(("\"", "'")):
            # A mapping starting on the dash line: "- key: value".
            key_indent = line.indent + (len(body) - len(body.lstrip("-").lstrip()) )
            synthetic = [_Line(key_indent, " " * key_indent + rest, line.lineno)]
            j = i + 1
            while j < len(lines) and lines[j].indent > indent:
                synthetic.append(lines[j])
                j += 1
            child, consumed = _parse_map(synthetic, 0, key_indent, rawlines)
            if consumed != len(synthetic):
                raise YamlLiteError(
                    f"line {synthetic[consumed].lineno}: bad indentation in list item"
                )
            items.append(child)
            i = j
            continue

        items.append(_scalar(rest))
        i += 1
    return items, i


def _read_block_scalar(
    lines: list[_Line], i: int, indent: int, rawlines: list[str], style: str
) -> tuple[str, int]:
    """Collect a folded (>) or literal (|) block scalar following line *i*."""
    header_lineno = lines[i].lineno
    collected: list[str] = []
    # Read from the raw source so blank lines inside the block are preserved.
    n = header_lineno  # rawlines is 0-indexed; header_lineno-1 is the header itself
    body_indent = None
    while n < len(rawlines):
        raw = rawlines[n]
        if raw.strip() == "":
            collected.append("")
            n += 1
            continue
        cur_indent = len(raw) - len(raw.lstrip(" "))
        if cur_indent <= indent:
            break
        if body_indent is None:
            body_indent = cur_indent
        collected.append(raw[body_indent:] if len(raw) > body_indent else raw.strip())
        n += 1
    while collected and collected[-1] == "":
        collected.pop()

    if style == "|":
        value = "\n".join(collected)
    else:  # folded: blank lines separate paragraphs, others join with a space
        paras, cur = [], []
        for ln in collected:
            if ln == "":
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
            else:
                cur.append(ln.strip())
        if cur:
            paras.append(" ".join(cur))
        value = "\n\n".join(paras)

    # Advance the token index past every consumed line.
    j = i + 1
    while j < len(lines) and lines[j].lineno <= n:
        j += 1
    return value, j
