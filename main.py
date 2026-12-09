from pathlib import Path

# Deterministic one-liner: the words an AI coding agent says as it deletes
# the code production was still running, in the instant before the outage.
LINE = "Deleting the unused code. Production, apparently, was the user."


def main():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
