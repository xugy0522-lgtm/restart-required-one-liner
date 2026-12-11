"""Write the one-line entry for make.fun's Restart Required bounty."""

import os

LINE = (
    "Restart required to install updates. Yes, now — mid-Zoom, boss watching, "
    "47 tabs and your unsaved spreadsheet open — to move a settings icon "
    "2 pixels. 'Remind me later' is decorative."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    if target == "entry.txt":
        print(LINE)


if __name__ == "__main__":
    main()
