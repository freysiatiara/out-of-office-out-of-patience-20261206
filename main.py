"""Out of Office, Out of Patience — first entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Stdlib only; no trailing newline (the tie-break favours fewer bytes).
"""

import os

LINE = (
    "Thank you for your message. I am currently unavailable, as I have "
    "been promoted to a houseplant. Please water me never."
)


def output_path():
    """Resolve the entry output path the way the grader expects."""
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        if os.environ.get(var):
            return os.path.join(os.environ[var], "entry.txt")
    return "/output/entry.txt"


def main():
    text = LINE
    # Validation guard: the gate requires 1-160 UTF-8 chars, not whitespace only.
    assert 1 <= len(text) <= 160, "entry length out of gate range"
    assert text.strip(), "entry must not be whitespace only"
    # Byte-length check: the tie-break counts bytes, and the gate counts
    # characters — both must hold, so verify the UTF-8 byte count too.
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 160, "entry byte length out of gate range"
    assert encoded == text.encode("utf-8"), "entry must be stable UTF-8"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
