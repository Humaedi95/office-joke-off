"""The Plant Got Promoted.

Entry for The One-Sentence Office Joke-Off on make.fun.
Writes one original office-life joke, in a single sentence and
under 200 characters, to /output/entry.txt for the judge.

The joke is built in two beats: a stand-up meeting that drags
on so long that even the office plant wants overtime, and a
manager who rewards the plant for the one thing it genuinely
does better than everyone else in the room -- growth.
"""

import os

SETUP = "Our stand-up ran so long the office plant filed for overtime"
PUNCHLINE = "management promoted it for showing the most growth"


def build_joke() -> str:
    """Join the setup and punchline into exactly one sentence."""
    return f"{SETUP}, and {PUNCHLINE}."


def check_joke(joke: str) -> None:
    """Fail loudly if the joke would miss the gate's limits."""
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke is {len(joke)} characters, gate allows 1-199")
    if not joke.strip():
        raise ValueError("joke must not be only white space")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("joke must be a single sentence ending in a period")


def output_path() -> str:
    """Where the judge reads the entry; overridable for local checks."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    joke = build_joke()
    check_joke(joke)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke)
    print(joke)
    print(f"({len(joke)} characters)")


if __name__ == "__main__":
    main()
