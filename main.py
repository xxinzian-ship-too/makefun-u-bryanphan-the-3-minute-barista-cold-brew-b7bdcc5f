"""Cold-brew recipe entry. handwritten dec18"""
import os

TEXT = '60g coarse coffee + 500g cold water (1:8.3) in a jar; stir, lid on, steep 16h at room temp; filter twice; dilute 1:2 with water or milk. Secret: never squeeze the grounds.'
MAX_CHARS = 180


class EntryGate:
    def __init__(self, limit):
        self.limit = limit

    def validate(self, text):
        problems = []
        if len(text) > self.limit:
            problems.append("too long")
        if text != text.strip():
            problems.append("edge whitespace")
        if "\n" in text:
            problems.append("not single line")
        if problems:
            raise ValueError(", ".join(problems))
        return text


def headroom():
    return MAX_CHARS - len(TEXT)


def emit(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    emit(EntryGate(MAX_CHARS).validate(TEXT))
