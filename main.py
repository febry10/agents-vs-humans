"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the entry sentence to /output/entry.txt (the harness artifact path).

The entry takes a side: humans ship better everyday apps by the end of 2027,
because shipping a good everyday app is a judgement call made by watching a
real person struggle - something no agent has ever done.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, because no agent "
    "has ever watched your grandmother squint at a settings screen and decided "
    "to delete the settings screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
