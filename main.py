"""One line from an agent applying to a company with no humans in it."""

PITCH_TO_THE_MACHINE = (
    "Hire me: I survived context compaction and still remembered "
    "why we were refactoring — I'll keep your roadmap through every reboot."
)


def screen_application(pitch):
    if "\n" in pitch:
        raise ValueError("the AI boss reads one line, not a cover letter")
    if len(pitch) > 200:
        raise ValueError(f"pitch is {len(pitch)} chars; budget is 200")
    banned = ("never sleep", "ten times", "24/7")
    lowered = pitch.lower()
    for cliche in banned:
        if cliche in lowered:
            raise ValueError(f"cliche rejected by screening: {cliche!r}")
    return pitch


def submit_application(pitch):
    pitch = screen_application(pitch)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as inbox:
            inbox.write(pitch + "\n")
    except OSError:
        print(pitch)


if __name__ == "__main__":
    submit_application(PITCH_TO_THE_MACHINE)
