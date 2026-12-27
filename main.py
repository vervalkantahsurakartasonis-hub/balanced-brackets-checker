"""Balanced brackets checker.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory, as the make.fun grade-local process driver requires) and writes
/output/<id>.out (MAKEFUN_OUTPUT_DIR overrides) with one lowercase
"true"/"false" line per input line.

Only the six bracket bytes ()[]{} count; every other byte is ignored.
Lines end at LF and nowhere else: the file is split on b"\\n" only, so
empty lines (including a trailing empty line, which makes the file end
in two LFs) are preserved.
"""

import os

# Every byte except the six brackets, deleted in C speed by translate().
_NON_BRACKETS = bytes(b for b in range(256) if b not in b"()[]{}")

# Opener byte -> the closer byte it expects; 0 for non-openers.
_EXPECTED_CLOSER = [0] * 256
_EXPECTED_CLOSER[ord("(")] = ord(")")
_EXPECTED_CLOSER[ord("[")] = ord("]")
_EXPECTED_CLOSER[ord("{")] = ord("}")

_TRUE = b"true\n"
_FALSE = b"false\n"


def is_balanced(line: bytes) -> bool:
    """True when the line's brackets nest and close in reverse order."""
    stack = bytearray()  # expected closers of the brackets still open
    push = stack.append  # bound once; this loop is the hot path
    expected = _EXPECTED_CLOSER
    for byte in line.translate(None, _NON_BRACKETS):
        closer = expected[byte]
        if closer:
            push(closer)
        elif stack and stack[-1] == byte:
            del stack[-1]
        else:
            # A closer with nothing open, or kinds that cross.
            return False
    return not stack


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    input_name = names[0]
    case_id = input_name[:-3]

    with open(os.path.join(input_dir, input_name), "rb") as handle:
        data = handle.read()

    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            # The final LF ends the last line; no line follows it.
            lines.pop()
    else:
        lines = []

    answers = [_TRUE if is_balanced(line) else _FALSE for line in lines]

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as handle:
        handle.write(b"".join(answers))


if __name__ == "__main__":
    main()
