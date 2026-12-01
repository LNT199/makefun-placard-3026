import os

ENTRY = "Air fryer, 2026: a countertop box bought to replace the oven and used almost entirely for frozen chips, its basket shaken halfway through each cycle by owners convinced the shaking made a difference."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
