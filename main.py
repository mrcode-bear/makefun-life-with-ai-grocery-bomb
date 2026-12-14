"""One Line, Real Laughs: Life With AI Assistants.

One funny line about daily life with AI assistants, at most 140
characters, written to /output/entry.txt.
"""
import os

LINE = (
    "I said 'make it shorter' so often my AI assistant now handles my "
    "grocery list like a bomb squad: 'Milk. Eggs. Step away. Done.'"
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
