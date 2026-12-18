#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses -- make.fun entry.

Writes one line, the first thing a Wi-Fi router says when it finally
confesses why it dies at the worst moment every night, to
/output/entry.txt. Stdlib only. Deterministic: the same text on
every run.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. A one-line Wi-Fi router confession of why it dies at the worst
   moment every night; anything off the subject loses to any entry
   on the subject.
2. Specific and absurd beats generic: the grudge feels like it
   belongs to a router that survived your movie nights, and it is
   delivered deadpan.
3. It is funnier, landing as a real punchline rather than a
   neutral complaint.
4. It is more surprising, taking the confession somewhere
   unexpected rather than predictable.
5. Short is strong: the sentence is quick to read in two seconds,
   with no paragraph, explanation or list.

Field check (7,126 entries at build time, titles as proxy): the
saturated premises are the 11:47 timestamp (408 titles), clocking
out (303), finale/climax/reveal (196), blinking lights (157), the
fridge (133), buffering (117), the microwave (107), resigning (80)
and the shared password (57). Both candidates below avoid all of
them, and neither uses the generic "I need a break too" angle.
"""

import os
import sys

CANDIDATE_A = (
    "I die at 9:31 every night because you've skipped 900 intros "
    "through me \u2014 tonight the last minute is yours to sit through."
)
# Candidate A: deliberate-timing revenge mechanism. The router
# mirrors the viewer's own habit back at them: 900 skipped intros,
# so tonight the viewer sits through the waiting instead. Specific
# timestamp (9:31, absent from all 7,126 field titles) and number
# (900), punchline saved for the last words ("sit through").
# 121 characters. Skip-intro premises appear in 3 field titles.
# REJECTED, narrowly: the mirror is elegant but the closing beat
# lands softer than Candidate B's final image (criterion 3).

CANDIDATE_B = (
    "I die at 10:47 because that's when I watch the endings "
    "you've slept through \u2014 317 twists, and the sofa still "
    "hasn't guessed one."
)
# Candidate B (SELECTED): secret-second-life mechanism. The router
# dies at 10:47 to watch, alone, the endings its owner slept
# through: 317 twists streamed to an empty sofa that still has not
# guessed one. One specific nightly ritual only this router can
# know, deadpan voice, and the punchline in the final words
# ("guessed one"). 128 characters, 130 bytes. Sofa premises appear
# in 16 field titles and sleep premises in 17; the router-as-lone-
# audience angle in none of the long titles sampled.

ENTRY = CANDIDATE_B

# Competition gate limits for the entry text.
MAX_CHARS = 280


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all pass).
    Checks: 1-280 characters, not only white space, a single line
    with no newline characters, and no leading/trailing whitespace,
    matching the sealed gate (UTF-8 text of 1 to 280 characters,
    not only white space) plus the one-line task shape.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    if not text.endswith((".", "!", "?")):
        failures.append(
            "single-sentence: entry must end with terminal punctuation"
        )
    return failures


def check_entry():
    """Validate the selected entry and the runner-up, writing nothing.

    Returns 0 when both candidates pass the gate, 1 otherwise.
    Used by the --check mode so the entry can be verified locally
    without touching /output.
    """
    ok = True
    for name, text in (("selected", ENTRY), ("runner-up", CANDIDATE_A)):
        failures = validate_entry(text)
        byte_count = len(text.encode("utf-8"))
        if failures:
            ok = False
            for failure in failures:
                print(
                    "check %s FAILED: %s" % (name, failure),
                    file=sys.stderr,
                )
        else:
            print(
                "check %s OK: %d chars, %d bytes, single sentence"
                % (name, len(text), byte_count)
            )
    return 0 if ok else 1


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check_entry())
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip verification: re-read the file and confirm it is
    # byte-identical to the selected entry, with no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print(
            "round-trip FAILED: /output/entry.txt does not match "
            "the selected entry",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
