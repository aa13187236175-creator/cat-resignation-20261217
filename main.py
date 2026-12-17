import os

LINE = (
    "Effective immediately, I resign: you call a half-full bowl dinner, "
    "applaud nothing at 3 a.m., and still expect me to supervise this household."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
