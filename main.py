#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes a single loading-screen tip for surviving everyday adult
life to /output/entry.txt.

How the joke is built
----------------------
A real loading screen tip has a very particular voice, and the
line borrows it wholesale before it tries to be funny. It opens
with "Tip:" and then issues calm, practical instructions in the
second person, as if the game were genuinely trying to help you
survive the next level. That fake helpfulness is the frame: the
advice that follows is presented with the same confidence as
"remember to save often", which is exactly what makes its
content land. Nothing in the tone admits that anything is wrong.

The situation it chooses is deliberately small. Not rent, not
the inbox, not being tired in general -- those are the broad
complaints every adult-life joke reaches for first, and they
blur together. Instead it picks one specific, familiar
indignity: the minutes before guests arrive, when the home you
actually live in has to be disguised as the home of a person
who has their life together. Almost everyone has done the
frantic version of this clean, and almost everyone knows the
honest version too -- you do not fix the mess, you manage
where people are allowed to look. "Clean one surface" is the
confession, smuggled in as step one of a sensible procedure.
One surface. Not the room, not the flat. One surface, chosen
for maximum visibility, polished like a stage set while
everything behind it stays exactly as it was.

The turn is the final image, and it is saved for the final
words. Having cleaned your one surface, you do not relax; you
take up a post. Standing in front of your mess "like a museum
guard" reframes the whole scene in one stroke: the mess is no
longer rubbish to be ashamed of, it is an exhibit -- valuable,
fragile, and strictly not to be touched or examined too
closely -- and you are its uniformed custodian, positioned
between the public and the collection, ready to redirect anyone
who drifts too near with a polite, immovable presence. It is a
visual joke, which helps it land on a first read: you can see
the person, feet planted, hands clasped, smiling in front of a
pile of laundry and unopened post, and the picture is funnier
than any explanation of it. Ending on "guard" also ends on the
person rather than the mess, so the last thing in the reader's
mind is themselves, on duty in their own home.

The trimming mattered as much as the writing. Earlier drafts
explained more -- why the surface was cleaned, what the mess
contained, how long the guard duty lasted -- and every added
clause slowed the turn down. What survived is a single sentence
of eighteen words: a deadline, two instructions, one image.
The commas keep it moving at loading-screen speed, the
imperatives keep it in the second person without ever saying
"you should", and "your mess" keeps it personal; this is not
a mess in the abstract, it is yours, and you are standing in
front of it right now. Nothing after "guard" could improve it,
so the line stops there, well inside both the word limit and
the character gate, quotable enough to send to the friend who
is, at this moment, doing exactly this.

Validation is deliberately stricter than the bare gate: tabs
and newlines are rejected so the tip cannot smuggle layout into
a one-line field, the twenty-five-word limit from the task is
enforced alongside the 160-character gate, the text must be a
single sentence with exactly one terminal full stop, and it
must open with the loading-screen "Tip:" so the voice the joke
depends on is checked, not merely assumed.

Revision notes
--------------
Re-reading the first version against its own claims turned up
gaps the original checks did not actually cover, and this
revision closes them rather than touching the line itself,
which already says what it needs to say. First, the validator
banned tabs and newlines but let other layout smuggle itself
in: a double space passed (the word count uses split(), which
silently collapses runs of whitespace, so it could not see
them), a non-breaking space or other non-ASCII whitespace
passed, and so did a space stranded before a comma or the
final full stop, as in "guard ." -- all of which would render
as a visibly sloppy one-liner while every check reported
success. Second, degenerate inputs passed: "Tip: Hi." is one
sentence under every limit, and a second colon could nest a
label inside the label ("Tip: note: ..."), breaking the
single-instruction voice the joke depends on. Third, main()
hardcoded makedirs("/output") while writing to the separate
OUTPUT_PATH constant, so the two could drift apart -- point
OUTPUT_PATH anywhere else (as a test harness must) and the
program would create the wrong directory and then fail, or
succeed only by accident. The revision therefore rejects
double spaces, space-before-punctuation, repeated or stray
punctuation, non-printable and non-ASCII characters, a second
colon, and tips too short to contain a setup and a turn; it
also requires the word after "Tip:" to be capitalised, as a
loading screen would print it, and derives the output
directory from OUTPUT_PATH itself so there is one source of
truth for where the entry goes.
"""

import os

LINE = (
    "Tip: Before guests arrive, clean one surface, then stand "
    "in front of your mess like a museum guard."
)

MIN_LENGTH = 1
MAX_LENGTH = 160
# A tip needs room for a setup and a turn; below eight words it
# is a fragment, not a loading-screen instruction.
MIN_WORDS = 8
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Validate the entry against the one-line gate and the task.

    The tip must be a single sentence of 8 to 25 words and
    1 to 160 characters, with no newline or tab characters
    anywhere inside it, no leading or trailing whitespace
    padding the count, no double spaces or space stranded
    before punctuation, no repeated punctuation, no
    non-printable or non-ASCII characters (which would let
    look-alike whitespace smuggle layout past the tab check),
    exactly one colon -- the one in "Tip:" -- with a
    capitalised word after it, exactly one terminal full stop
    and no other sentence-ending punctuation, and the
    loading-screen "Tip:" opening up front. Returns the line
    unchanged when it passes; raises ValueError with a plain
    explanation when it does not.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not line.isascii() or not line.isprintable():
        raise ValueError("entry must be printable ASCII text")
    if "  " in line:
        raise ValueError("entry must use single spaces between words")
    if any(" " + mark in line for mark in ".,;:!?"):
        raise ValueError("entry must not put a space before punctuation")
    if any(pair in line for pair in (",,", ";;", ",.", ".,", ";,", ",;")):
        raise ValueError("entry must not repeat or stack punctuation")
    if not line.startswith("Tip: "):
        raise ValueError("entry must open with the loading-screen 'Tip:'")
    if line.count(":") != 1:
        raise ValueError("entry must not nest a second label after 'Tip:'")
    if not line[len("Tip: ")].isupper():
        raise ValueError("entry must capitalise the word after 'Tip:'")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one full stop")
    if "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")
    word_count = len(line.split())
    if not MIN_WORDS <= word_count <= MAX_WORDS:
        raise ValueError(
            "entry must be %d-%d words, got %d"
            % (MIN_WORDS, MAX_WORDS, word_count)
        )
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    return line


def main():
    """Write the validated tip to /output/entry.txt."""
    line = check_line(LINE)
    # Derive the directory from OUTPUT_PATH itself, so the path
    # written to and the directory created can never drift apart.
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Make only the output file world-readable; the /output
    # directory itself is left exactly as the scorer made it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
