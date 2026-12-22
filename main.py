"""Minimal deterministic entrypoint for the make.fun egg breakfast bounty."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import sys

EGG_LINE = (
    "Fry the egg hard until the edges are lace and the yolk still runs, "
    "then spoon a heap of chili crisp over the top: crackle, heat and salt in one move."
)
CHAR_LIMIT = (1, 199)
EXPECTED_SHA256 = "04a96c97b11050d9c9fcbe5e9c78244bd0c4f90572a527c8e1ad6c549b5fb7b6"
EGG_TITLE = "Lace-Edged Egg, Chili Crisp Crown"


def validate_single_line(text: str) -> None:
    """Validate that text is non-empty, single-line, and free of line breaks."""
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must not contain newline or carriage return characters.")
    lines = text.splitlines()
    if len(lines) != 1 or lines[0] != text:
        raise ValueError("Entry must be a single line without Unicode line breaks.")


def validate_entry(text: str) -> bytes:
    """Validate entry constraints and return its UTF-8 encoded payload."""
    validate_single_line(text)

    if not (CHAR_LIMIT[0] <= len(text) <= CHAR_LIMIT[1]):
        raise ValueError(
            f"Entry length {len(text)} is outside allowed range {CHAR_LIMIT[0]}..{CHAR_LIMIT[1]}."
        )

    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "#" in text:
        raise ValueError("Entry must not contain URLs or hashtags.")

    payload = text.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"Entry SHA-256 mismatch: expected {EXPECTED_SHA256}, got {digest}."
        )
    return payload


def resolve_output_path() -> Path:
    """Resolve and create the target output directory, returning entry.txt path."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_dir or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def verify_written_entry(output_path: Path, expected_payload: bytes) -> tuple[int, int, str]:
    """Re-read entry.txt and verify exact UTF-8 bytes, length, single-line, and SHA-256."""
    actual_bytes = output_path.read_bytes()
    if actual_bytes != expected_payload:
        raise ValueError("Written bytes do not match expected payload.")

    actual_text = actual_bytes.decode("utf-8", errors="strict")
    verified_payload = validate_entry(actual_text)
    if verified_payload != actual_bytes:
        raise ValueError("Re-encoded UTF-8 payload does not match written bytes.")

    digest = hashlib.sha256(actual_bytes).hexdigest()
    return len(actual_text), len(actual_bytes), digest


def main() -> int:
    """Validate, write, and verify the egg breakfast entry."""
    try:
        payload = validate_entry(EGG_LINE)
        output_path = resolve_output_path()
        output_path.write_bytes(payload)

        verify_strict = os.environ.get("MAKEFUN_VERIFY") == "1"
        char_count, byte_count, digest = verify_written_entry(output_path, payload)
        if verify_strict and (char_count != len(EGG_LINE) or byte_count != len(payload)):
            raise ValueError("Strict MAKEFUN_VERIFY length assertion failed.")

        if os.environ.get("MAKEFUN_VERBOSE") == "1":
            print(f"title={EGG_TITLE}", file=sys.stderr)
            verify_label = "strict verification OK" if verify_strict else "verification OK"
            print(
                f"output={output_path} chars={char_count} bytes={byte_count} "
                f"sha256={digest} {verify_label}",
                file=sys.stderr,
            )
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
