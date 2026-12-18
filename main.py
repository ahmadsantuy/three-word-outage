import os

LINE = "Migration Migrated Away (half our users now live in staging)"


def main() -> None:
    assert len(LINE.split(" (")[0].split()) == 3
    assert 1 <= len(LINE) <= 140
    assert len((LINE + "\n").encode("utf-8")) <= 141
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
