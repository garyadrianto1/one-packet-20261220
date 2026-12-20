import os

ENTRY = "Stir in a fistful of chopped aged kimchi with its brine and the bowl goes bright, funky, and alive, like a stew that took all day."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def _guarded_main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as probe:
            probe.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as fallback:
            fallback.write(ENTRY)


main = _guarded_main


if __name__ == "__main__":
    main()
