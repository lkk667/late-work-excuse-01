"""One-liner entry for make.fun's "One Line Only: The Late-for-Work Excuse Contest".

The joke is a deadpan office-door excuse: the narrator's alarm clock is
framed as a negotiating partner that broke their deal on purpose, leaving
the narrator late but, in their own telling, completely innocent. The humor
comes from treating a mundane gadget failure as a deliberate betrayal, then
owning the lateness with mock formality.
"""

LINE = "My alarm and I had a mutual agreement, and it chose violence, so here I am, fashionably late and entirely blameless."

def validate(line: str) -> None:
    """Check the entry against the competition gate (1-120 chars, not only whitespace)."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


validate(LINE)

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
