import os

opener = "Sorry I vanished mid-call,"
culprit = " the microwave challenged me to a duel"
referee = " and your cat was refereeing"
perch = " from on top of me."
excuse = opener + culprit + referee + perch
print(excuse)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(excuse + "\n")
