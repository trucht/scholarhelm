"""Read the current checks or prepare a validated append to a private Markdown log."""

import argparse
from datetime import date
from pathlib import Path
import re
import sys


SIGNATURE = "# ScholarHelm · Lessons v1"
HEADER = re.compile(
    r"## (\d{4}-\d{2}-\d{2}) \| ([a-z][a-z0-9-]{1,51}) \| "
    r"(trial|active|paused|retired) \| (case|user|official|hypothesis) \| "
    r"(pass|fail|untested)"
)


def sections(text, *, full):
    chunks = re.split(r"(?=^## )", text, flags=re.M)
    intro = chunks.pop(0).strip()
    if (full and intro.split("\n")[0] != SIGNATURE) or (not full and intro):
        raise ValueError("Unexpected record header or event preamble")
    if not full and not chunks:
        raise ValueError("Missing event")
    for chunk in chunks:
        lines = [line.strip() for line in chunk.splitlines() if line.strip()]
        match = HEADER.fullmatch(lines[0])
        if not match or len(lines) != 6 or not all(
            re.fullmatch(r"- \*\*[^*]+\*\* \S.*", line) for line in lines[1:]
        ):
            raise ValueError("Expect a dated event and five labelled bullets")
        stamp, key, state, source, result = match.groups()
        date.fromisoformat(stamp)
        if state == "active" and (source == "hypothesis" or result != "pass"):
            raise ValueError(f"{key} cannot be activated without evidence and a pass")
        yield stamp, key, state, source, result, tuple(lines[1:]), chunk.strip()


def review(text, events=None):
    current = {}
    additions = []
    for full, data in [(True, text), (False, events)]:
        if data is None:
            continue
        for event in sections(data, full=full):
            stamp, key, state, source, result, details, block = event
            previous = current.get(key)
            # A later pause must still work after an intervening reactivation.
            if previous and previous[2:6] == event[2:6]:
                if full:
                    raise ValueError(f"Duplicate event in history for {key}")
                continue
            if previous:
                if stamp < previous[0]:
                    raise ValueError(f"Backdated change for {key}")
                if previous[2] == "retired" and state == "active":
                    raise ValueError(f"Reopen {key} as a trial before reactivation")
                if previous[2] == "active" and state == "trial":
                    raise ValueError(f"Pause {key} with evidence before retesting")
            current[key] = event
            if not full:
                additions.append(block)
    return current, additions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--append", type=Path, help="new Markdown events only")
    parser.add_argument("--out", type=Path, help="new private file, never the original")
    args = parser.parse_args()
    if bool(args.append) != bool(args.out):
        parser.error("Use --append and --out together")
    try:
        text = args.log.read_text(encoding="utf-8-sig")
        events = args.append.read_text(encoding="utf-8") if args.append else None
        current, additions = review(text, events)
        if args.out:
            if not additions:
                print("No change. Do not save a new version.")
                return
            updated = text.rstrip() + "\n\n" + "\n\n".join(additions) + "\n"
            review(updated)
            with args.out.open("x", encoding="utf-8") as dest:
                dest.write(updated)
            print(f"Prepared {len(additions)} new event(s). Private save still required.")
            return
        for key, event in sorted(current.items()):
            if event[2] in ("active", "trial"):
                print(event[-1], end="\n\n")
            else:
                print(f"{key} | {event[2]} | {event[0]} | inactive")
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
