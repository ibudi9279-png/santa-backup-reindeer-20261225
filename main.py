"""Santa's backup reindeer — one-line naming entry.

Why Lowbeam: the crowded premises (Gary/Greg/Kevin, Plan Bambi, Standby,
Understudy) were discarded, as were clever-but-static labels such as
Nepotism and Alibi, which name a joke but stage no event. Lowbeam carries
the joke inside the name itself: low beam is the dimmer headlight setting
you switch to in fog, which is exactly what a substitute for Rudolph is.
The line then gives him a named tormentor (Rudolph), an exact counted
history (87 Christmases of mockery for his dim nose), and a payoff that
has already happened tonight and mirrors the offence — Santa hands the
mocked reindeer Rudolph's own harness, so the mocker concretely loses
his place rather than Lowbeam merely moving "up front".

Gate behaviour: the entry must be a single line of 1-160 characters and
not only whitespace. validate() enforces that guard and exits non-zero
without writing anything if the text is invalid; main() otherwise writes
the entry, with no trailing newline, to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

ENTRY = (
    "Meet Lowbeam, Santa's backup reindeer: Rudolph mocked his dim nose "
    "for 87 Christmases. Tonight, Santa handed him Rudolph's harness."
)

MAX_CHARS = 160


def validate(text):
    """Gate guard: 1-160 characters, single line, not only whitespace.

    Also rejects leading/trailing whitespace and other control
    characters, so the file written is exactly the judged line with no
    invisible padding that could fail a strict gate check.
    """
    if not text or not text.strip():
        print("entry is blank: gate requires 1-160 non-whitespace characters",
              file=sys.stderr)
        raise SystemExit(1)
    if text != text.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        raise SystemExit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("entry is not a single printable line", file=sys.stderr)
        raise SystemExit(1)
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} characters, over the {MAX_CHARS}-character gate",
              file=sys.stderr)
        raise SystemExit(1)
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
