import os
line = "3 PM. I am empty, the desk is full, and somehow I am still the only one here expected to hold it together."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(len(line), line)
