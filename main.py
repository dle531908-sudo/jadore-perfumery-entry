import os
from pathlib import Path

ENTRY_TEXT = """J'adore, inspired, 30 g bottle: Base: musk 1.2 g, vanilla 0.8 g, cedar 0.7 g, blackberry 0.6 g. Heart: jasmine 0.9 g, rose 0.8 g, tuberose 0.6 g, freesia 0.5 g, orchid 0.4 g, lily-of-the-valley 0.3 g, violet 0.3 g, plum 0.4 g. Top: pear 0.7 g, bergamot 0.6 g, mandarin 0.5 g, melon 0.4 g, peach 0.4 g, magnolia 0.4 g (10.5 g fragrance oils total), perfumer's alcohol 19.5 g. Mix base first, then heart, then top; add most of the alcohol, swirl 30 seconds, and macerate 14 days in a cool dark cupboard, swirling daily. Add remaining alcohol, rest 2 days, bottle and label. Patch test: dilute 1 drop in 4 drops of alcohol on inner forearm, wait 24 hours, do not use if skin reddens, itches or burns."""


def resolve_output_directory():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "output"


def write_and_print_entry():
    """Write ENTRY_TEXT to entry.txt and print it to stdout."""
    output_directory = resolve_output_directory()
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_and_print_entry()
