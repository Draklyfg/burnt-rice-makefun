import os

ENTRY = "1. Off the heat now—don't stir, or smoke spreads. 2. Spoon top rice into a warm bowl, leaving the bottom 2 cm and every brown bit behind. 3. Drape a clean damp towel over the bowl 5 minutes to pull the burnt smell, then fork-fluff and serve dry."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
