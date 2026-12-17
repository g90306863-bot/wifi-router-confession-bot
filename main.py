import os
from pathlib import Path


WINNING_LINE = "I shut down every night at 9:17 because you blamed my buffering during movie night; the villain deserves to finish his monologue."


def main():
    # No input is needed; keep the configured input directory respected without reading it.
    os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WINNING_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
