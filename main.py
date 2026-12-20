import os
import pathlib

MESSAGE = "Update: mailman defeated, couch cushion exploded by itself, and I ate your shoe as a precaution. Send treats."


def main():
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n")


if __name__ == "__main__":
    main()
