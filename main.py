"""One Line: Your Wi-Fi Router Finally Confesses.

One line, one sentence: the router's first words, confessing why it dies
at the worst moment every night. The brief wants specific and absurd
over generic, delivered deadpan -- the grudge only a router that has
survived your evenings would hold.

Drafts considered while writing this:
  - the neighbour's baby monitor telling it, in Morse, that it peaked
    in 2019, and it needing a minute;
  - cutting out at the film's climax so you can experience suspense too,
    after 14,000 hours of your buffering;
  - a custody arrangement with the microwave over the 2.4GHz band, with
    your boss's calls forever scheduled on the microwave's weekends.
The custody version won: it is technically true that microwaves wreck
2.4GHz Wi-Fi, which makes the router's deadpan grievance feel earned
rather than random, and it lands in two seconds.
"""

import os
import stat
from pathlib import Path

# One sentence, comfortably inside the 1-280 character gate. It is the
# router speaking in first person, confessing -- not a narrator
# explaining the router -- because the brief is a confession.
LINE = (
    "I die at the worst moment because the microwave and I share "
    "custody of the 2.4GHz band, and you keep scheduling your boss's "
    "calls on its weekends."
)

# Fail loudly here, at authoring time, rather than scoring zero against
# the sealed 1-280 character gate in the grader. One sentence means the
# only full stop is the last character (the decimal in 2.4GHz aside).
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
assert "\n" not in LINE and LINE.endswith("."), "one line, one sentence"


def output_dir() -> Path:
    """Resolve where entry.txt belongs.

    /output is the grader's mount; OUTPUT_DIR redirects a local run to a
    scratch folder; ./output covers a developer machine with neither.
    """
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # World-readable so the grader's user can read it; chmod the file
    # only, never the output directory (a root-owned mount there).
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
