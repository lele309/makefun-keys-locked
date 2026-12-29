from pathlib import Path

keys_line = "We didn't lock you out on purpose; we saw the spare key under the mat telling the whole street where we lived, so we staged an intervention and slammed the door for privacy."
keys_target = Path("/output/entry.txt")
keys_target.parent.mkdir(parents=True, exist_ok=True)
keys_target.write_text(keys_line.strip())
