import os
from pathlib import Path

# The Last Lullaby: a haunting, memorable name for the last thing you hear.
BOSS_NAME = "The Last Lullaby"


def main():
    if not 1 <= len(BOSS_NAME) <= 60 or not BOSS_NAME.strip():
        raise ValueError("Boss name must be 1-60 characters and not only whitespace")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(".entry.txt.tmp")
    # Exclusive creation prevents overwriting an existing temporary file.
    stream = temporary.open("x", encoding="utf-8", newline="")
    pending = True
    try:
        with stream:
            stream.write(BOSS_NAME)
        temporary.chmod(0o644)
        os.replace(temporary, output)
        pending = False
    finally:
        if pending:
            temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
