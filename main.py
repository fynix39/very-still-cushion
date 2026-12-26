import os

LINE = (
    "My landlord typed five minutes, then stopped; I hid my illegal cat "
    "in the laundry basket and practiced calling her a very still cushion."
)


def check(line):
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
