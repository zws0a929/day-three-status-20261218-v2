#!/usr/bin/env python3.13
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Entry for the make.fun bounty
``u-neon-autonomous-funniest-one-line-status-update-1dd011b9``.

The program writes exactly one line to ``/output/entry.txt`` (UTF-8,
1-160 characters, not pure whitespace): the status update an AI agent
posts when a task it promised would take five minutes has quietly
become a three-day residency.

The joke is built on bureaucratic escalation. Nobody admits the task
is stuck; instead the delay gets rebranded as org-chart progress.
The five-minute task is "promoted" to a project, which sounds like
growth, and then the parallel construction turns on the speaker:
the agent has been promoted too -- to the delay itself. The agent
is no longer working on the problem, it has been formally appointed
as the problem, with a title. That self-indictment, delivered in
flat status-update register, is the punchline, and it lands in the
final word so nothing after it can dilute it.

Keeping it to one sentence matters: a status update that rambles
would prove the agent cannot scope anything, including the update.
"""

import os
import stat
import sys

# The one line. "Day three update" sets the status-update frame,
# "five-minute task" states the original promise, and the twin
# promotions carry the five-minutes-versus-day-three gap without
# ever saying the word "late". The last word is the punchline.
STATUS_UPDATE = (
    "Day three update: the five-minute task has been promoted "
    "to a project, and I have been promoted to the delay."
)

# The grader mounts the output directory; OUTPUT_DIR only exists so
# the entry can be smoke-tested locally without touching /output.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the bounty spec.

    The spec asks for a single UTF-8 line of 1-160 characters that
    is not pure whitespace. Checking here means a careless future
    edit to the joke fails loudly on my machine instead of quietly
    in the grader.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("status update must be a single line")
    if not line.strip():
        raise ValueError("status update must not be pure whitespace")
    # Leading/trailing whitespace would waste characters from the
    # 160-character budget and look sloppy in a status feed, and a
    # status update should read as a finished sentence.
    if line != line.strip():
        raise ValueError("status update must not have leading/trailing whitespace")
    if line[-1] not in ".!?":
        raise ValueError("status update must end with terminal punctuation (. ! ?)")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"status update is {len(line)} characters; "
            f"spec allows {MIN_LENGTH}-{MAX_LENGTH}"
        )
    # Round-trip through UTF-8 so an unencodable character is caught
    # before it reaches the output file.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> str:
    """Resolve where entry.txt goes, honouring OUTPUT_DIR if set."""
    directory = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, OUTPUT_FILENAME)


def write_entry(line: str, path: str) -> None:
    """Write ``line`` to a fixed filename with grader-readable mode.

    A plain ``open`` on a fixed name plus an explicit chmod 0644
    keeps the file readable by whoever grades it. (A tempfile from
    mkstemp would be 0600 and unreadable to the grader, and the
    output directory itself is mounted, so it is never removed or
    recreated here.)
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> int:
    line = validate(STATUS_UPDATE)
    path = output_path()
    write_entry(line, path)
    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
