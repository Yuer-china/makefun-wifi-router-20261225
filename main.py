line = "Sorry I dropped your call right at 'we need to talk'; your neighbor's microwave shares my 2.4GHz and I thought you both needed space."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
