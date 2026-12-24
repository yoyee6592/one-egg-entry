import os

ENTRY = "Fry one egg in chili crisp until the edges lace, spoon the spicy oil over the runny yolk, and slide it onto buttered toast — crispy, saucy, and seriously upgraded in 90 seconds."

def main():
    # Final entry: single line, within the 199-character limit.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
