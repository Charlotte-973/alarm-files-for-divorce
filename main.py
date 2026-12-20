"""One-line text from an alarm clock after the fifth snooze.

Candidates dueled against the judge brief (funny first, then specific
morning detail, relatable, convincingly alarm-clock-like):
1. Gym-promise condolences from the shoes by the door.
2. Blanket is not a co-worker; 9 a.m. meeting missed from bed.
3. Forty-five minutes of snoozing vs. shower, breakfast, traffic lie.
4. Alarm filing for divorce: hit every nine minutes, blanket cuddled
   like it pays rent.
5. Cold floor wins the negotiation conducted from under the blanket.
Winner: 4 -- the divorce frame is the clock's own grievance, the
nine-minute interval is alarm-specific, and the blanket/rent image
is concrete and repeatable. The gym and meeting lines are relatable
but read as narration about the owner, not the clock speaking.

Revision: cut "That's the" and "keep" for a deadpan two-beat open,
and spent the saved characters on the consequence the brief prizes
-- the blanket now also "covers your 9 a.m.", so the joke lands on
the missed meeting instead of stopping at rent.
"""
import os

TEXT = (
    "Fifth snooze. I'm filing for divorce: you hit me every nine "
    "minutes, then cuddle the blanket like it pays rent and covers "
    "your 9 a.m."
)


def output_dir():
    """Where the grader expects entry.txt.

    MAKEFUN_OUTPUT_DIR wins when set (local runs, sandboxed checks);
    the bare /output mount is the fallback the harness provides.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    """Write text as entry.txt inside directory, world-readable.

    The umask is pinned before creating anything so the file mode
    does not depend on the caller's shell, and chmod afterwards
    covers the case where entry.txt already existed with a
    stricter mode from an earlier run.
    """
    os.umask(0o022)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(TEXT, output_dir())


if __name__ == "__main__":
    main()
