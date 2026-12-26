import os

ENTRY = "My cat fell asleep across both shoes, which legally makes them a bed, so I had to wait for the tenant to wake up.\n"

assert len(ENTRY.strip()) <= 160, len(ENTRY.strip())
print(ENTRY, end="")
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except Exception:
    pass
