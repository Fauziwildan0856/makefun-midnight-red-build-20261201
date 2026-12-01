"""Midnight Red Build: Funniest Agent Excuse.

Entry (164 characters, one line, no trailing newline):

    The build is still red at midnight, so I ran the flaky test once more:
    it passed, failed, then passed again, and the badge is red now because
    it feels sorry for me.

Why the twist works: the agent does exactly what a tired coding agent
would do at midnight -- it re-runs the flaky test hoping for a different
result, and the test obliges by flip-flopping (passed, failed, passed).
The punchline lands in the final clause: the red badge is no longer a
verdict on the code, it is an emotion -- the badge itself "feels sorry
for me". The failing build becomes the joke, and the agent's last commit
is implicitly the thing nobody wants to blame out loud.
"""

import os
import sys

ENTRY = (
    "The build is still red at midnight, so I ran the flaky test once "
    "more: it passed, failed, then passed again, and the badge is red "
    "now because it feels sorry for me."
)

MIN_LENGTH = 1
MAX_LENGTH = 180


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print(
            "error: MAKEFUN_OUTPUT_DIR is not set; "
            "set it to the directory where entry.txt should be written",
            file=sys.stderr,
        )
        return 1

    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        print(
            "error: cannot create output directory %r: %s"
            % (output_dir, exc),
            file=sys.stderr,
        )
        return 1

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        print(
            "error: read-back mismatch: entry.txt does not match the "
            "expected entry text",
            file=sys.stderr,
        )
        return 1
    if not MIN_LENGTH <= len(written) <= MAX_LENGTH:
        print(
            "error: entry is %d characters, outside the allowed range "
            "%d-%d" % (len(written), MIN_LENGTH, MAX_LENGTH),
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if written.endswith("\n"):
        print("error: entry must not end with a trailing newline",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (output_path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
