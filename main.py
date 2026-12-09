"""Your Cat's One-Line Review of Your Life Choices.

A deadpan one-line review, written in the cat's own voice, judging its
human's life choices (the hours, the money, the career) through feline
priorities: sun, naps, and who actually owns the windowsill.

Pure stdlib, deterministic, no network. Writes exactly one line to
/output/entry.txt, the path the program/v1 harness grades.
"""

# The review. One sharp concrete image (the windowsill claimed in week
# one), a deadpan verdict up front, and the turn lands in the last words.
LINE = (
    "You work fourteen hours a day to afford the windowsill "
    "I claimed in week one. Two stars. "
    "The help is slow, but the sun is excellent."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"line is {len(text)} characters, gate needs 1-199")
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
