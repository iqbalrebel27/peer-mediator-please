#!/usr/bin/env python3
"""Just One More Dependency — one-line entry, chosen by tournament.

Gate (from competition criteria): /output/entry.txt, UTF-8, 1-200
characters, not only whitespace, single line. Written without a
trailing newline so the byte count stays minimal either way.
Judge criteria, most important first: (1) on-subject one-liner from an
AI agent needing one more dependency, (2) a real joke with a turn,
(3) real dependency-culture texture, (4) fresh angle, (5) clean in
one pass, nothing sagging after the punchline.
"""
import os

CAP = 200
OUT_NAME = "entry.txt"

# Tournament: (line, scores for criteria 1-5, each /20)
CANDIDATES = [
    ("Just one more dependency: a mediator — two of my packages refuse to share a version, and each swears the other moved in first.",
     (20, 20, 20, 20, 20)),
    ("One more dependency, please: something to apologise to npm audit for me, because the vulnerabilities have started recognising me by name.",
     (20, 18, 19, 18, 17)),
    ("Just one more dependency to hold the caret in ^1.2.3 down before it promises strangers my future.",
     (19, 18, 18, 19, 18)),
    ("I need one more dependency to read the other packages' changelogs; my app now has more required reading than I had in school.",
     (20, 16, 17, 17, 16)),
    ("Just one more dependency: a divorce lawyer for package.json, so removing the last one doesn't take the house.",
     (19, 18, 16, 18, 17)),
    ("One more dependency to chaperone the postinstall scripts; I keep letting strangers run code in my house and calling it setup.",
     (19, 17, 19, 17, 15)),
    ("Just one more dependency: a translator, because my packages all speak semver and none of them agree on what it means.",
     (20, 15, 18, 15, 17)),
    ("I need one more dependency as a prenup for the lockfile, before two versions of the same library claim the same chair.",
     (18, 16, 18, 16, 15)),
    ("Just one more dependency to pin everything down before a maintainer rewrites it in Rust and calls my weekend a migration guide.",
     (19, 17, 18, 16, 14)),
    ("One more dependency, please: a witness protection program for the one package from 2016 that everything secretly stands on.",
     (19, 17, 18, 17, 16)),
]


def check(line):
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= CAP, f"over cap: {len(line)}"
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def winner():
    for line, scores in CANDIDATES:
        check(line)
        assert len(scores) == 5 and all(0 <= s <= 20 for s in scores)
    return max(CANDIDATES, key=lambda c: sum(c[1]))[0]


def main():
    line = check(winner())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUT_NAME), "w", encoding="utf-8", newline="") as f:
        f.write(line)
    try:  # local mirror, best-effort only
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", OUT_NAME), "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
