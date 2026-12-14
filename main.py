import os

ENTRY = "[deploy] Thank you for your patience — I have kindly removed the only database backup to free up space for our flawless launch."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
