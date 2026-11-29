"""The Info tab's text, put together from its sources, and put into the shipped files.

    python tools/info_text.py          rebuild the Info of Dust-Bowl-real-place.nlogox and
                                       Dust-Bowl-real-place-native.nlogox from the sources
    python tools/info_text.py --check  say whether the Info in both files is what the sources give

Source: src/info.md (the whole Info, as approved and shipped).
build_model.py uses assemble() too.
"""
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parents[1]
repo = here.parents[1]

# The only places this Info names the modeling software: the caption line of a picture it drew and the
# reference under Software.
ALLOWED_LOGOS = ("Rendered by Logos modeling software", "Logos modeling software")


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def assemble():
    """The Info tab's text: src/info.md, which is the approved Info as shipped (the earlier pieces,
    the place, the rules, the county history and the closing sections, were edited in the model files
    after review, so the one file replaced them)."""
    return read(here / "src" / "info.md")


def check_words(text):
    probe = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # placeholders for pictures
    for ok in ALLOWED_LOGOS:
        probe = probe.replace(ok, "")
    # "Logos" may also name its repository link under Software
    probe = probe.replace("https://github.com/well-noted/Logos", "")
    for word in ("Logos", "Schl" + "ee", "sister", "Dust-Bowl-fixed", "native engine", "same_numbers", "tests/"):
        if word in probe:
            sys.exit(f"the Info tab names {word!r}")


def splice(path, text, write):
    body = path.read_bytes().decode("utf-8")
    crlf = "\r\n" in body
    norm = body.replace("\r\n", "\n")
    start = norm.index("<info><![CDATA[") + len("<info><![CDATA[")
    end = norm.index("]]></info>")
    new = norm[:start] + text + norm[end:]
    if write:
        path.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
    return norm[start:end] == text


if __name__ == "__main__":
    text = assemble()
    check_words(text)
    write = "--check" not in sys.argv
    for name in ("Dust-Bowl-real-place.nlogox", "Dust-Bowl-real-place-native.nlogox"):
        same = splice(here / name, text, write)
        print(name, "Info matches the sources" if same else ("Info written" if write else "Info DIFFERS from the sources"))
