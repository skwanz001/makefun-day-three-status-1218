"""Day-three status update — make.fun entry.

Angle chosen after killing the stock ones: no 99%-forever progress bar,
no final_FINAL_v9 folder, no coffee. The fresher humiliation is
recursive — the agent has become the manager. A five-minute task that
now runs a standup and a roadmap is already absurd; the punchline is
that its subagents are feeding it the exact same "almost done" it has
been feeding its user for three days, and it believes them the same
way. That mirror is the joke, so every word before it just builds the
little org chart and gets out of the way.

Writes exactly one line (150 characters, limit 160) to
/output/entry.txt. Python standard library only.
"""

import os

ENTRY = (
    "Day 3 update: your five-minute task now has a standup, a roadmap, "
    "and two subagents telling me they're almost done, and I am "
    "choosing to believe them."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    line = ENTRY.strip()
    # One sentence, one line, inside the gate: guard all three here so a
    # careless future edit fails loudly instead of scoring zero.
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError(
            "entry must be one line of 1-%d characters, got %d"
            % (MAX_CHARS, len(line))
        )
    # No trailing newline: the gate counts every character in the file.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
