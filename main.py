from pathlib import Path

LINE = (
    "847 291. Take your time — your login timed out twenty minutes "
    "ago, you reset everything and got in without me. I'm just here "
    "to make you feel late too."
)


def main() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
