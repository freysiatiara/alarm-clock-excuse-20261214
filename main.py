import os

LINE = (
    "You set me for 7, hit snooze four times till 7:36, then blame me "
    "\u2014 today I saved us the argument and started at 7:36."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert all(ord(c) >= 32 and ord(c) != 127 for c in LINE), "control character in entry line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
