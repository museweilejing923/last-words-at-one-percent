"""Last words at 1 percent: a phone dies as it lived."""
import os, sys
ENTRY = "Tell my 47 unread notifications I died as I lived: face-down, on silent, vibrating under your pillow at 3 a.m."
MAX_LEN = 200
SUBJECT_WORDS = ("47", "notifications", "3 a.m.")
PUNCHLINE = "face-down"
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("last words are blank")
    if len(line) > MAX_LEN: reject(f"last words run past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("last words carry a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("last words are not encodable as UTF-8")
def validate_subject(line):
    for word in SUBJECT_WORDS:
        if word not in line: reject(f"last words must keep {word}")
def validate_punchline(line):
    if PUNCHLINE not in line: reject(f"last words must land on {PUNCHLINE}")
    if not line.endswith("."): reject("last words must close with a period")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_punchline(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
