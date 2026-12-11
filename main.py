"""Write the Moon's one-line review of Earth to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Four billion years hauling your tides, and lately you glow all night "
    "and stare back: beautiful tenants, already trashing the place."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
