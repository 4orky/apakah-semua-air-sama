# One line, in Indonesian, answering whether all water is the same, and why.
# The brief: a single line, at most 140 characters, in Indonesian — funny,
# sharp, or poetic, straight to the point. The judge reads entries two at a
# time and weighs, in this order: a one-line answer on subject with a reason,
# wit, sharpness, clarity, originality.
# Thirteen lines were written by hand and marked 0-10 on those five measures,
# in the brief's order. The highest total wins; a shorter line wins a tie, so
# the pick never depends on the order the lines were written in.
# The winning line went through one more edit after scoring: an earlier draft
# opened "Semua air itu H2O, tapi ..." and paused on an em dash before the
# punchline. The edit swaps "itu" for "sama-sama", echoing the question's own
# word "sama", and swaps the em dash for a comma, leaving the line pure ASCII
# at 139 of the 140 allowed characters. The observation itself — three waters
# treated three ways, same chemistry, different fate — is untouched.
import hashlib
import pathlib

MAX_CHARS = 140
OUT_PATH = pathlib.Path("/output/entry.txt")

# Each entry: (line, marks) with marks in the brief's order — on subject with
# a reason, wit, sharpness, clarity, originality.
ENTRIES = [
    ("Tidak, semua air memang H2O — tapi air keran rasanya besi, air hujan rasanya langit, dan air mata rasanya tagihan yang belum dibayar.", (9, 8, 7, 9, 7)),
    ("Tidak: air mineral dijual Rp5.000, air keran gratis, air mata mahal — padahal ketiganya sama-sama H2O yang pura-pura beda kasta.", (9, 9, 9, 9, 8)),
    ("Semua air sama-sama basah, tapi tidak sama: air sumur bikin perut mules, air galon bikin dompet mules — bedanya cuma siapa yang sakit.", (9, 9, 8, 8, 8)),
    ("Tidak, kalau semua air sama, kenapa air hujan gratis tapi air mineral botol harganya bisa beli makan siang?", (8, 7, 7, 9, 6)),
    ("Semua air itu H2O, tapi air zamzam didoakan, air keran diklorin, dan air mataku diasinkan oleh cicilan — kimianya sama, nasibnya beda.", (10, 9, 10, 9, 9)),
    ("Tidak: air laut asin karena iri, air tawar tawar karena pasrah, dan air mataku asin karena gajian telat — semua H2O, beda cerita.", (9, 8, 7, 8, 7)),
    ("Sama-sama H2O, tapi air keran bikin tehmu rasa besi, air hujan bikin bajumu basah, dan air mata bikin mantanmu merasa menang.", (8, 8, 7, 8, 8)),
    ("Tidak, semua air tidak sama: yang dari langit gratis, yang dari botol Rp5.000, dan yang dari mataku harganya satu kenangan.", (9, 8, 8, 9, 8)),
    ("Semua air kelihatan sama sampai kamu minum: air sumur rasanya tanah, air galon rasanya plastik, dan air mata rasanya penyesalan.", (9, 8, 8, 9, 7)),
    ("Tidak: kalau semua air sama, kenapa ikan mati di air tawar yang salah, dan kenapa dompetku mati di air mineral yang mahal?", (8, 8, 7, 8, 7)),
    ("Semua air sama-sama H2O, bedanya cuma label: yang berlabel mineral dijual mahal, yang tak berlabel diminum diam-diam dari keran.", (9, 8, 9, 9, 8)),
    ("Tidak — air hujan jatuh gratis dari langit, air mineral naik harga tiap tahun, dan air mataku jatuh gratis tiap kali ingat cicilan.", (9, 8, 8, 9, 7)),
    ("Semua air sama-sama H2O, tapi air zamzam didoakan, air keran diklorin, dan air mataku diasinkan oleh cicilan, kimianya sama, nasibnya beda.", (10, 10, 10, 9, 9)),
]


def check_line(line):
    """Refuse any line that breaks the brief's gate, naming the break."""
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if len(line) > MAX_CHARS:
        raise ValueError("line breaks the %d-character gate at %d" % (MAX_CHARS, len(line)))
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if line[-1] not in ".?!":
        raise ValueError("line must end with terminal punctuation: " + repr(line))
    if "air" not in line.casefold() and "H2O" not in line:
        raise ValueError("line must answer about water: " + repr(line))


def check_marks(marks, line):
    if len(marks) != 5:
        raise ValueError("each line needs five marks, one per brief criterion: " + repr(line))
    if any(mark < 0 or mark > 10 for mark in marks):
        raise ValueError("marks must sit between 0 and 10: " + repr(line))


def pick(entries):
    """Highest total wins; on a tie the shorter line wins, then the earlier one."""
    best = None
    best_key = None
    for line, marks in entries:
        check_line(line)
        check_marks(marks, line)
        key = (sum(marks), -len(line))
        if best_key is None or key > best_key:
            best_key = key
            best = line
    return best


def margin(entries):
    """Best total and runner-up total, so the run shows how close the race was."""
    totals = sorted((sum(marks) for _, marks in entries), reverse=True)
    return totals[0], totals[1]


def emit(line):
    """Write the winner to /output/entry.txt and prove the bytes match."""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")
    saved = OUT_PATH.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    if digest != hashlib.sha256(line.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt bytes drifted from the chosen line")
    text = saved.decode("utf-8")
    if text != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(text.strip()) < 1 or len(text.strip()) > MAX_CHARS:
        raise ValueError("entry.txt slipped outside its gate")
    if text.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if text[-1] not in ".?!":
        raise ValueError("entry.txt must end with terminal punctuation")
    print(line)
    print("sha256: " + digest + " (" + str(len(text)) + " chars, " + str(len(text.split())) + " words)")


def main():
    best, second = margin(ENTRIES)
    emit(pick(ENTRIES))
    print("margin: %d over runner-up %d" % (best, second))


if __name__ == "__main__":
    main()
