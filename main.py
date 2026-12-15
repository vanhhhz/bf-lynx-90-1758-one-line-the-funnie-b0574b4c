import os

LINE = "Sorry I'm late, I accidentally joined a funeral procession to skip a red light and had to stay for the eulogy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
