from pathlib import Path

# The Last Lullaby: a haunting, memorable name for the last thing you hear.
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("The Last Lullaby", encoding="utf-8")
output.chmod(0o644)
