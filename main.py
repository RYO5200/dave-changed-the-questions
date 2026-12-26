"""One-line prediction for everyday life in 2030.

Draft notes: avoid the crowded fridge, calendar-agent and grandma-drone
angles. A strong line needs a person, a stake, one clear picture, a proper
name, a short final beat, and no explanation of its own joke.
"""

from pathlib import Path

# Title: Dave Changed the Questions Again
PREDICTION = (
    "In 2030, I'll prove I'm human to my bank. My bank will prove it's "
    "human to me. We'll both fail. Dave changed the questions again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PREDICTION, encoding="utf-8")
    print(PREDICTION)


if __name__ == "__main__":
    main()
