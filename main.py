"""Write one houseplant excuse sentence to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "I died of thirst licking condensation off the window while you were "
    "on holiday posting ocean selfies, so the mockery finished what the "
    "drought started."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-empty sentence")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in a period")

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)

    fd, temp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
