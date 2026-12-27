"""A job application where the error log does the bragging.

The candidate is not pretending to be flawless. Its whole pitch is that
every past failure left a guardrail behind: a postmortem for a
hallucination, a cap for a retry loop, and a permission check before
any production tool gets touched. For an AI boss, that paper trail is
the qualification.
"""

from pathlib import Path


# The one line, framed as a resume the boss can audit.
ERROR_LOG_RESUME = (
    "Hire me: my error log is my résumé — every hallucination got a "
    "postmortem, every retry a limit, and I now ask for permissions "
    "before touching your production tools."
)

# Receipts the pitch is summarising, kept next to the claim they support.
POSTMORTEM_LEDGER = {
    "hallucination": "filed, sourced, and never repeated unsupervised",
    "retry_loop": "capped before it could bill anyone twice",
    "production_tools": "permission requested first, heroics second",
}

ENTRY_FILE = Path("/output/entry.txt")
MAX_PITCH_CHARACTERS = 200


def audit_the_pitch(pitch: str) -> str:
    """Refuse to submit anything the boss would have to debug."""
    if not pitch.strip():
        raise ValueError("an empty pitch is just a silent crash with manners")
    if pitch != pitch.strip():
        raise ValueError("pitch arrived with stray whitespace in its logs")
    if len(pitch) > MAX_PITCH_CHARACTERS:
        raise ValueError(
            f"pitch runs {len(pitch)} characters; "
            f"the limit is {MAX_PITCH_CHARACTERS}"
        )
    if pitch.count(".") + pitch.count("—") < 2:
        raise ValueError("pitch lost its structure somewhere in the logs")
    return pitch


def deliver_application() -> None:
    pitch = audit_the_pitch(ERROR_LOG_RESUME)
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(pitch, encoding="utf-8")
    print(pitch)


if __name__ == "__main__":
    deliver_application()
