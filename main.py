import os

LINE = (
    "At 12:13 a.m. I checked out my sister's labeled dumplings "
    "from the fridge library and returned the container "
    "overdue."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
