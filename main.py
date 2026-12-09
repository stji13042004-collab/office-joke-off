"""Write the one-sentence office joke to /output/entry.txt."""

import os

# Candidates considered (office-life first, then a surprising turn,
# originality over stock clichés, clarity on one read, economy):
# 1. Our wellness room has a lock, a beanbag, and a booking calendar,
#    because at this company even crying needs a meeting invite.
# 2. When the new hire asked why the office plant gets fed weekly
#    while our pay hasn't grown in three years, management promoted
#    the plant.
# 3. Our daily stand-up ran so long that by my turn I'd finished the
#    task, quit, and been rehired as a consultant to explain it.
# 4. HR gave us a meditation app with a leaderboard, so now I'm
#    losing at relaxing to Kevin from Sales.
# Chosen: candidate 4. Corporate wellness turned competitive is a
# fresh premise (no meeting-that-could-be-an-email cliché), the turn
# lands in one read, "losing at relaxing" is the paradox in three
# words, and ending on a named coworker from Sales gives it the
# specific, lived-in sting judges reward. "somehow" adds the
# narrator's incredulity without padding the line.
ENTRY = (
    "HR gave us a meditation app with a leaderboard, and somehow "
    "I'm losing at relaxing to Kevin from Sales."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip()
    assert "\n" not in ENTRY  # one sentence, one line
    assert ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
