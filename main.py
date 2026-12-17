from pathlib import Path

SETUP = (
    "The README says only 'works on my machine' because my machine has the one "
    "cursed .env, three undocumented global packages, and a timezone bug I now "
    "worship as a feature"
)
PUNCHLINE = "anywhere else, the code is legally a rumor."
ENTRY = " — ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
