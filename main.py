"""Entry: the honest restart-required popup, in one line.

Revision: made the popup confess the unsaved-tab cost up front.
"""
import os

TEXT = (
    "Restart required: one update, three mysteries, and your 40 unsaved tabs close in "
    "10 minutes unless you perform the ancient ritual of 'Remind me tomorrow'."
)


def main():
    assert 1 <= len(TEXT) <= 199, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
