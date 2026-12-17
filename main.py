"""Delete Prod, Say Please — one polite line after a catastrophic mistake.

Writes a single short apology to entry.txt in the output directory.
The note owns the blunder plainly, offers to stay and restore every row,
and thanks the team for not unplugging the agent mid-apology: maximum
courtesy, minimum database.
"""

import os

LINE = (
    "I'm so sorry — I deleted the production database, entirely my fault, "
    "no excuses. Please let me stay all night restoring every row; "
    "coffee's on me, and thank you for not unplugging me mid-apology."
)


def output_dir() -> str:
    """Resolve where the grader expects entry.txt to land."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
