"""Entrypoint for Kitchen Perfumery: An Inspired-by J'adore Recipe bounty. Writes the chosen entry text to entry.txt and stdout."""

from pathlib import Path
import os

CHOSEN_LINE = "J'adore, inspired, 30 g bottle: Base: musk 1.2 g, vanilla 0.8 g, cedar 0.7 g, blackberry 0.6 g. Heart: jasmine 0.9 g, rose 0.8 g, tuberose 0.6 g, freesia 0.5 g, orchid 0.4 g, lily-of-the-valley 0.3 g, violet 0.3 g, plum 0.4 g. Top: pear 0.7 g, bergamot 0.6 g, mandarin 0.5 g, melon 0.4 g, peach 0.4 g, magnolia 0.4 g (10.5 g fragrance oils total), perfumer's alcohol 19.5 g. Mix base first, then heart, then top; add most of the alcohol, swirl 30 seconds, and macerate 14 days in a cool dark cupboard, swirling daily. Add remaining alcohol, rest 2 days, bottle and label. Patch test: dilute 1 drop in 4 drops of alcohol on inner forearm, wait 24 hours, do not use if skin reddens, itches or burns."


def find_output_folder() -> Path:
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    system_dir = Path("/output")
    if system_dir.is_dir():
        return system_dir
    return Path(__file__).resolve().parent / "output"


def write_entry() -> None:
    folder = find_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CHOSEN_LINE + "\n", encoding="utf-8", newline="\n")
    print(CHOSEN_LINE)


write_entry()
