"""Single-candidate deterministic HTML extraction wrapper."""

from __future__ import annotations

import hashlib
import importlib
import importlib.metadata
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from preflight_contracts import BoundaryFailure, SyntheticBoundaryError, validate_synthetic_root

MODULE_ID = "DMSV_C2B_P0_HTML_EXTRACTOR_WRAPPER@v1"
SCHEMA_VERSION = "C2B_P0_HTML_EXTRACTOR_v1"
PARSER_DISTRIBUTION = "html5lib"
TREE_BUILDER = "etree"

_META_CHARSET_RE = re.compile(
    br"<meta\b[^>]*\bcharset\s*=\s*[\"']?\s*([A-Za-z0-9._-]+)",
    re.IGNORECASE,
)
_WHITESPACE_RE = re.compile(r"[ \t\n\f\r]+")
_EXCLUDED = {"script", "style", "noscript", "template", "svg", "canvas"}
_BLOCK = {
    "address", "article", "aside", "blockquote", "caption", "dd", "div", "dl",
    "dt", "fieldset", "figcaption", "figure", "footer", "form", "h1", "h2",
    "h3", "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p",
    "pre", "section", "table", "tbody", "tfoot", "thead", "tr", "ul",
}
_CELL = {"td", "th"}


@dataclass(frozen=True)
class HtmlExtractionResult:
    disposition: str
    derived_bytes: bytes
    derived_sha256: str | None
    parser_version: str | None
    parser_module_sha256: str | None
    failure: str | None


def _local_name(tag: Any) -> str:
    text = str(tag)
    return text.rsplit("}", 1)[-1].lower()


def _normalized_text(text: str | None) -> str:
    return _WHITESPACE_RE.sub(" ", text or "").strip()


def _hidden(attributes: dict[str, str]) -> bool:
    if "hidden" in attributes:
        return True
    if attributes.get("aria-hidden", "").strip().lower() == "true":
        return True
    style = {
        key.strip().lower(): value.strip().lower()
        for key, value in (
            part.split(":", 1)
            for part in attributes.get("style", "").split(";")
            if ":" in part
        )
    }
    return (
        style.get("display") == "none"
        or style.get("visibility") == "hidden"
        or style.get("content-visibility") == "hidden"
    )


def _emit(node: Any, output: list[str]) -> None:
    tag = _local_name(node.tag)
    attributes = {_local_name(k): str(v) for k, v in node.attrib.items()}
    if tag in _EXCLUDED or _hidden(attributes):
        return
    if tag == "link" and attributes.get("rel", "").lower() == "stylesheet":
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "external CSS")
    if tag == "br":
        output.append("\n")
    text = _normalized_text(node.text)
    if text:
        output.append(text)
    children = list(node)
    for index, child in enumerate(children):
        child_tag = _local_name(child.tag)
        _emit(child, output)
        tail = _normalized_text(child.tail)
        if tail:
            output.append(tail)
        if child_tag in _CELL and index < len(children) - 1:
            output.append("\t")
        elif child_tag in _BLOCK:
            output.append("\n")
    if tag in _BLOCK:
        output.append("\n")


def _finalize(tokens: list[str]) -> bytes:
    joined = "".join(tokens)
    joined = re.sub(r" *\t *", "\t", joined)
    joined = re.sub(r" *\n *", "\n", joined)
    joined = re.sub(r"\n+", "\n", joined)
    joined = re.sub(r" +", " ", joined)
    return joined.strip(" \n\t").encode("utf-8")


def extract_html(
    synthetic_root: str | Path,
    source_bytes: bytes,
    *,
    http_charset: str | None,
    expected_parser_version: str,
    expected_parser_module_sha256: str,
) -> HtmlExtractionResult:
    validate_synthetic_root(synthetic_root)
    meta = _META_CHARSET_RE.search(source_bytes[:4096])
    meta_charset = meta.group(1).decode("ascii").lower() if meta else None
    header_charset = http_charset.lower().replace("_", "-") if http_charset else None
    normalized = {value.replace("_", "-") for value in (header_charset, meta_charset) if value}
    if not normalized or normalized - {"utf-8", "utf8"} or len(normalized) != 1:
        return HtmlExtractionResult("PENDING", b"", None, None, None, "CHARSET")
    try:
        decoded = source_bytes.decode("utf-8", "strict")
    except UnicodeDecodeError:
        return HtmlExtractionResult("PENDING", b"", None, None, None, "INVALID_UTF8")
    try:
        distribution = importlib.metadata.distribution(PARSER_DISTRIBUTION)
    except importlib.metadata.PackageNotFoundError:
        return HtmlExtractionResult("PENDING", b"", None, None, None, "TOOL_UNAVAILABLE")
    parser_module = importlib.import_module(PARSER_DISTRIBUTION)
    module_path = Path(parser_module.__file__).resolve(strict=True)
    module_hash = hashlib.sha256(module_path.read_bytes()).hexdigest()
    if distribution.version != expected_parser_version or module_hash != expected_parser_module_sha256:
        return HtmlExtractionResult(
            "PENDING", b"", None, distribution.version, module_hash, "TOOL_IDENTITY_MISMATCH"
        )
    parser = parser_module.HTMLParser(
        tree=parser_module.getTreeBuilder(TREE_BUILDER),
        namespaceHTMLElements=True,
    )
    root = parser.parse(decoded)
    tokens: list[str] = []
    try:
        _emit(root, tokens)
    except SyntheticBoundaryError:
        return HtmlExtractionResult(
            "PENDING", b"", None, distribution.version, module_hash, "VISIBILITY_AMBIGUOUS"
        )
    derived = _finalize(tokens)
    return HtmlExtractionResult(
        "ACCEPT",
        derived,
        hashlib.sha256(derived).hexdigest(),
        distribution.version,
        module_hash,
        None,
    )
