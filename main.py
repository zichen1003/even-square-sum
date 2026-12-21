"""Sum of squares of the even integers in the single input line.

Reads the only file in the input directory (``<id>.in``: one line of
space-separated decimal integers, each up to 1,000 digits, optionally
negative) and writes the exact sum of the squares of the even integers
(0 and negative evens included; 0 when there are none) as a decimal
integer plus a line feed to ``<id>.out`` in the output directory.

Directories come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set
(local grading), falling back to /input and /output (the grader).
Standard library only.
"""

import os


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in *data*.

    Parity is read from each token's last byte, so odd integers (however
    large) are never converted; even ones go through int() for exact
    arbitrary-precision arithmetic. Splitting on arbitrary whitespace
    tolerates a missing final newline and any extra spacing.
    """
    total = 0
    for token in data.split():
        # Last byte is the final digit; 48/50/52/54/56 are '0'/'2'/'4'/'6'/'8'.
        # Indexing avoids allocating a one-byte slice for every token.
        if token[-1] in (48, 50, 52, 54, 56):
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    in_name = next((n for n in names if n.endswith(".in")), names[0])
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as fh:
        fh.write(str(solve(data)).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
