import os

ENTRY = 'By 2030, my fridge will judge my life choices out loud, and honestly, it will have a point.'


def main():
    assert ENTRY.startswith("By 2030,") and ENTRY.endswith(".")
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
