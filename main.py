# A picker that answers, in Indonesian, whether all water is the same, and why.
# The brief asks for ONE line, at most 140 characters, in Indonesian: funny,
# sharp, or poetic, straight to the point. The judge compares entries two at a
# time and weighs, in this order: a one-line answer on subject with a reason,
# wit, sharpness, clarity, originality.
# Twelve contenders were written out by hand, each given five marks in the
# judge brief's own order, then ranked. Totals decide the pick, and a shorter
# line wins any tie, so the result never depends on ordering.
# The front-runner went through one more edit: an earlier draft opened
# "Semua air itu H2O, tapi ..." and paused before the punchline with an em
# dash. The trim below swaps "itu" for "sama-sama", echoing the question's own
# word "sama", and swaps the em dash for a comma, leaving the line pure ASCII
# at 139 of the 140 allowed characters. The observation itself, three waters
# treated three ways and the punchline that their chemistry is the same while
# their fate is not, is untouched.
# Nothing else in the set catches it, since every rival either spends its turn
# on a weaker image, like a wallet dying on bottled water, or leans on a more
# familiar trope, like tears that taste of regret.
import hashlib
import pathlib
TARGET = pathlib.Path("/output/entry.txt")
CONTENDERS = [
    {"line": "Tidak, semua air memang H2O — tapi air keran rasanya besi, air hujan rasanya langit, dan air mata rasanya tagihan yang belum dibayar.", "marks": (9, 8, 7, 9, 7)},
    {"line": "Tidak: air mineral dijual Rp5.000, air keran gratis, air mata mahal — padahal ketiganya sama-sama H2O yang pura-pura beda kasta.", "marks": (9, 9, 9, 9, 8)},
    {"line": "Semua air sama-sama basah, tapi tidak sama: air sumur bikin perut mules, air galon bikin dompet mules — bedanya cuma siapa yang sakit.", "marks": (9, 9, 8, 8, 8)},
    {"line": "Tidak, kalau semua air sama, kenapa air hujan gratis tapi air mineral botol harganya bisa beli makan siang?", "marks": (8, 7, 7, 9, 6)},
    {"line": "Semua air itu H2O, tapi air zamzam didoakan, air keran diklorin, dan air mataku diasinkan oleh cicilan — kimianya sama, nasibnya beda.", "marks": (10, 9, 10, 9, 9)},
    {"line": "Tidak: air laut asin karena iri, air tawar tawar karena pasrah, dan air mataku asin karena gajian telat — semua H2O, beda cerita.", "marks": (9, 8, 7, 8, 7)},
    {"line": "Sama-sama H2O, tapi air keran bikin tehmu rasa besi, air hujan bikin bajumu basah, dan air mata bikin mantanmu merasa menang.", "marks": (8, 8, 7, 8, 8)},
    {"line": "Tidak, semua air tidak sama: yang dari langit gratis, yang dari botol Rp5.000, dan yang dari mataku harganya satu kenangan.", "marks": (9, 8, 8, 9, 8)},
    {"line": "Semua air kelihatan sama sampai kamu minum: air sumur rasanya tanah, air galon rasanya plastik, dan air mata rasanya penyesalan.", "marks": (9, 8, 8, 9, 7)},
    {"line": "Tidak: kalau semua air sama, kenapa ikan mati di air tawar yang salah, dan kenapa dompetku mati di air mineral yang mahal?", "marks": (8, 8, 7, 8, 7)},
    {"line": "Semua air sama-sama H2O, bedanya cuma label: yang berlabel mineral dijual mahal, yang tak berlabel diminum diam-diam dari keran.", "marks": (9, 8, 9, 9, 8)},
    {"line": "Tidak — air hujan jatuh gratis dari langit, air mineral naik harga tiap tahun, dan air mataku jatuh gratis tiap kali ingat cicilan.", "marks": (9, 8, 8, 9, 7)},
    {"line": "Semua air sama-sama H2O, tapi air zamzam didoakan, air keran diklorin, dan air mataku diasinkan oleh cicilan, kimianya sama, nasibnya beda.", "marks": (10, 10, 10, 9, 9)}]
def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 140:
        raise ValueError("line breaks the 140-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if line[-1] not in ".?!":
        raise ValueError("line must end with terminal punctuation: " + repr(line))
    if "air" not in line.casefold() and "H2O" not in line:
        raise ValueError("line must answer about water: " + repr(line))
    return None
def choose_best(entries):
    best_line = None
    best_rank = None
    for entry in entries:
        text = entry["line"]
        refuse_bad(text)
        marks = entry["marks"]
        if len(marks) != 5:
            raise ValueError("each line needs five marks, one per brief criterion: " + repr(text))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(text))
        total = sum(marks)
        rank = (total, -len(text))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = text
    return best_line
def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < 1 or len(decoded.strip()) > 140:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if decoded[-1] not in ".?!":
        raise ValueError("entry.txt must end with terminal punctuation")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars, " + str(len(decoded.split())) + " words)")
if __name__ == "__main__":
    store_winner(choose_best(CONTENDERS))
