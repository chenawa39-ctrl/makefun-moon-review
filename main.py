import os

LINE = "Four billion years dragging oceans, watching lights blink on, and all you grew was a species that looked up and argued over who owns me."

def main():
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    assert LINE.strip(), "line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
