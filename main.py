from pathlib import Path

line = "My Wi-Fi didn't quit; it's just buffering my excuse in stunning 4K."
print(line)
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")





