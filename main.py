import os
import tempfile

LINE = "shh. five more. i'll skip coffee, brush my teeth in the shower, wear yesterday's shirt. just five."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # the bounty wants one line, 1-160 chars. check before writing anything
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE

    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
            f.flush()
            os.fsync(f.fileno())
        # mkstemp makes 0600, grader wants a normal readable file
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
