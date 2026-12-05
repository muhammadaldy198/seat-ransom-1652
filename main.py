import os
# A tiny ransom note, printed politely by the check-in flow.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("The airline app checked me in, moved me to a middle seat, then offered my old seat back for $38.\n")
