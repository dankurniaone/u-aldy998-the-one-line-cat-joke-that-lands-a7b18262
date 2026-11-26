"""The One-Line Cat Joke That Lands — make.fun entry.

Writes one line to /output/entry.txt: a cat joke with a setup and a turn.
Gate: UTF-8, 1-200 chars. The winning line is 130 chars, 70 spare.
The winner beats the runner-up on specificity: a dead mouse delivered
twice is a concrete scene, while the adoption joke is a one-beat setup.

Tournament (specificity / surprise / freshness), winner 5/5/4 = 14:
  dead mouse at 3 AM, thanked her, second mouse — 5/5/4 = 14 (winner)
  told the cat she is adopted, she packs my bags — 4/5/4 = 13
  $40 bed, sleeps in the box on my keyboard mid-interview — 5/4/3 = 12
  cat typed fffffffff, published it, more likes than my writing — 4/4/4 = 12
  laptop knocked off, cat sits where it was like I got fired — 4/4/4 = 12
  vet says overweight, cat says vet lucky carrier has a zip — 4/4/3 = 11
  2 AM sits on my chest purring like a landlord collecting rent — 4/4/3 = 11
  favourite toy $2 spring, second favourite the $300 lamp — 4/3/3 = 10
"""
import sys
from pathlib import Path

LINE = (
    "My cat brought me a dead mouse at 3 AM. I thanked her. "
    "She brought a second one, because apparently my gratitude was unconvincing."
)

CANDIDATES = [
    ("dead mouse at 3 AM, thanked her, second mouse", 5, 5, 4),
    ("told the cat she is adopted, she packs my bags", 4, 5, 4),
    ("$40 bed, sleeps in the box on my keyboard mid-interview", 5, 4, 3),
    ("cat typed fffffffff, published it, more likes than my writing", 4, 4, 4),
    ("laptop knocked off, cat sits where it was like I got fired", 4, 4, 4),
    ("vet says overweight, cat says vet lucky carrier has a zip", 4, 4, 3),
    ("2 AM sits on my chest purring like a landlord collecting rent", 4, 4, 3),
    ("favourite toy $2 spring, second favourite the $300 lamp", 4, 3, 3),
]


def check():
    n = len(LINE)
    ok = 1 <= n <= 200 and LINE.strip() != ""
    print(f"{'VALID' if ok else 'INVALID'}: {n} chars, {len(LINE.split())} words, "
          f"{200 - n} spare under the 200-char gate")
    return 0 if ok else 1


def self_test():
    out = Path("/tmp/cat-joke-self-test.txt")
    out.write_text(LINE + "\n", encoding="utf-8")
    again = out.read_text(encoding="utf-8")
    assert again == LINE + "\n", "round-trip mismatch"
    print("self-test: byte-identical")
    return 0


def tournament():
    print("candidate tournament (specificity / surprise / freshness):")
    for name, spec, surp, fresh in CANDIDATES:
        total = spec + surp + fresh
        mark = " <-- winner" if total == 14 else ""
        print(f"  {spec}/{surp}/{fresh} = {total:2d}  {name}{mark}")
    return 0


def write_entry():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    if "--self-test" in argv:
        return self_test()
    if "--tournament" in argv:
        return tournament()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
