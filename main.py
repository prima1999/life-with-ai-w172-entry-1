import os

LINE = "I speak to my family in prompts — 'Shorter, warmer, no bullet points' — and my husband answered with three options and a follow-up question."


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
