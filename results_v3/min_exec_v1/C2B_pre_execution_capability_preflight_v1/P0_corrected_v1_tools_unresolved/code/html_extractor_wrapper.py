"""Single-candidate deterministic HTML extraction wrapper."""

from __future__ import annotations

import hashlib
import importlib
import importlib.metadata
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    canonical_json_bytes,
    sha256_bytes,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_HTML_EXTRACTOR_WRAPPER@v2"
SCHEMA_VERSION = "C2B_P0_HTML_EXTRACTOR_v2"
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
_MANIFEST_FIELDS = {
    "schema_version",
    "status",
    "wrapper_raw_sha256",
    "parser_distribution",
    "parser_version",
    "parser_module_sha256",
    "dependency_inventory_sha256",
    "tree_builder",
    "arguments",
    "rules_sha256",
}


@dataclass(frozen=True)
class HtmlExtractionResult:
    disposition: str
    derived_bytes: bytes
    derived_sha256: str | None
    extractor_manifest_sha256: str
    invocation_count: int
    failure: str | None


def _local_name(tag: Any) -> str:
    return str(tag).rsplit("}", 1)[-1].lower()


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


def _append_text(output: list[str], text: str | None) -> None:
    if not text:
        return
    leading = text[0].isspace()
    trailing = text[-1].isspace()
    core = _WHITESPACE_RE.sub(" ", text).strip()
    if not core:
        if output and output[-1] not in {" ", "\n", "\t"}:
            output.append(" ")
        return
    if leading and output and output[-1] not in {" ", "\n", "\t"}:
        output.append(" ")
    output.append(core)
    if trailing:
        output.append(" ")


def _emit(node: Any, output: list[str]) -> None:
    tag = _local_name(node.tag)
    attributes = {_local_name(k): str(v) for k, v in node.attrib.items()}
    if tag in _EXCLUDED or _hidden(attributes):
        return
    if tag == "link" and attributes.get("rel", "").lower() == "stylesheet":
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "external CSS")
    if tag == "br":
        output.append("\n")
    _append_text(output, node.text)
    children = list(node)
    for index, child in enumerate(children):
        child_tag = _local_name(child.tag)
        _emit(child, output)
        _append_text(output, child.tail)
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


def _distribution_inventory(distribution: importlib.metadata.Distribution) -> str:
    rows: list[dict[str, str | int]] = []
    for relative in sorted(distribution.files or (), key=lambda item: str(item)):
        path = Path(distribution.locate_file(relative)).resolve(strict=True)
        if path.is_file():
            payload = path.read_bytes()
            rows.append(
                {
                    "path": str(relative),
                    "size": len(payload),
                    "raw_sha256": sha256_bytes(payload),
                }
            )
    return sha256_bytes(canonical_json_bytes(rows))


def verify_html_manifest(
    manifest: Mapping[str, Any],
    expected_manifest_sha256: str,
) -> str:
    if set(manifest) != _MANIFEST_FIELDS:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "HTML manifest")
    manifest_hash = sha256_bytes(canonical_json_bytes(dict(manifest)))
    if manifest_hash != expected_manifest_sha256:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "HTML manifest")
    wrapper_hash = sha256_bytes(Path(__file__).resolve(strict=True).read_bytes())
    if wrapper_hash != manifest["wrapper_raw_sha256"]:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "HTML wrapper")
    if (
        manifest["schema_version"] != "C2B_P0_HTML_EXTRACTOR_MANIFEST_v1"
        or manifest["parser_distribution"] != PARSER_DISTRIBUTION
        or manifest["tree_builder"] != TREE_BUILDER
        or manifest["arguments"] != []
    ):
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "HTML manifest values")
    return manifest_hash


def extract_html(
    synthetic_root: str | Path,
    source_bytes: bytes,
    *,
    http_charset: str | None,
    extractor_manifest: Mapping[str, Any],
    expected_manifest_sha256: str,
) -> HtmlExtractionResult:
    validate_synthetic_root(synthetic_root)
    manifest_hash = verify_html_manifest(extractor_manifest, expected_manifest_sha256)
    if extractor_manifest["status"] != "AVAILABLE_FROZEN":
        return HtmlExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_UNAVAILABLE"
        )
    meta = _META_CHARSET_RE.search(source_bytes[:4096])
    meta_charset = meta.group(1).decode("ascii").lower() if meta else None
    header_charset = http_charset.lower().replace("_", "-") if http_charset else None
    normalized = {value.replace("_", "-") for value in (header_charset, meta_charset) if value}
    if not normalized or normalized - {"utf-8", "utf8"} or len(normalized) != 1:
        return HtmlExtractionResult("PENDING", b"", None, manifest_hash, 0, "CHARSET")
    try:
        decoded = source_bytes.decode("utf-8", "strict")
    except UnicodeDecodeError:
        return HtmlExtractionResult("PENDING", b"", None, manifest_hash, 0, "INVALID_UTF8")
    try:
        distribution = importlib.metadata.distribution(PARSER_DISTRIBUTION)
    except importlib.metadata.PackageNotFoundError:
        return HtmlExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_UNAVAILABLE"
        )
    if (
        distribution.version != extractor_manifest["parser_version"]
        or _distribution_inventory(distribution)
        != extractor_manifest["dependency_inventory_sha256"]
    ):
        return HtmlExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_IDENTITY_MISMATCH"
        )
    parser_module = importlib.import_module(PARSER_DISTRIBUTION)
    module_path = Path(parser_module.__file__).resolve(strict=True)
    if sha256_bytes(module_path.read_bytes()) != extractor_manifest["parser_module_sha256"]:
        return HtmlExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_IDENTITY_MISMATCH"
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
            "PENDING", b"", None, manifest_hash, 1, "VISIBILITY_AMBIGUOUS"
        )
    derived = _finalize(tokens)
    return HtmlExtractionResult(
        "ACCEPT",
        derived,
        hashlib.sha256(derived).hexdigest(),
        manifest_hash,
        1,
        None,
    )
