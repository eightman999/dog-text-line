import os
import pathlib

MESSAGE = "URGENT: the mailman came again. I barked. He left. You are welcome. Also the couch cushion exploded on its own."


def main():
    output_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n")


if __name__ == "__main__":
    main()
