#!/usr/bin/env python3
"""Check that every quotation in a review is in the document, word for word.

    python3 check_quotes.py review.md document.txt [more.txt ...]

The document is plain text or Markdown. For a PDF, give the text that
`pdftotext paper.pdf paper.txt` writes. For LaTeX or HTML, give the text that
`pandoc -t plain --wrap=none` writes, not the source: markup inside a sentence
would hide the quote. Give each reference file that the review quotes too,
in the same form.

The script takes each span in double quotes in the review that is at least
--min characters long (default 15). It skips code blocks, and inline code that
holds a quotation mark. A quote may run over a line break, but not over an
empty line. A quote with "..." in it is checked part by part. Before it
compares, it ignores case, line breaks, hyphens at line ends, emphasis marks,
link targets and the difference between straight and curly quotes.

A part that is still not found is compared once more with the hyphens inside
words taken out of both sides. pdftotext can drop the hyphen of a compound
that is split over two lines: "English-" and "to-German" come out as
"Englishto-German". A hyphen counts as inside a word only with a letter on
each side, so a minus sign and a range of numbers still have to match.

It prints each quote it couldn't find, with its line in the review, and says
how many shorter quotes it didn't check. It exits with 0 if it found all that
it checked, 1 if it missed any, and 2 if it couldn't read a file.

A quote that is not found is one of three things: a paraphrase in quotation
marks, a quote from somewhere else (my `notes=`, another work), or text that the
extraction broke (a formula, a table cell). Look at the page to tell which.
An odd number of straight quotation marks in a paragraph shifts the pairs, so
the script warns about it. The script reads local files only.
"""

import argparse
import re
import sys
import unicodedata

# A quote: from an opening mark to the next closing mark, not over an empty line.
QUOTED = re.compile(r'["\u201c]((?:[^"\u201c\u201d\n]|\n(?![ \t]*\n))+)["\u201d]')
ELLIPSIS = re.compile(r"\[\s*(?:\.\.\.|\u2026)\s*\]|\.\.\.|\u2026")
INLINE_CODE = re.compile(r"`[^`\n]*`")
HAS_QUOTE_MARK = re.compile(r'["\u201c\u201d]')
# A hyphen with a letter on each side. "-5" and "3-4" don't match.
HYPHEN_IN_WORD = re.compile(r"(?<=[^\W\d_])-(?=[^\W\d_])")


def normalise(text):
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)      # [text](url) -> text
    text = re.sub(r"\\([^A-Za-z0-9\s])", r"\1", text)           # \* -> *
    text = re.sub(r"[\u2018\u2019\u201a\u2032]", "'", text)
    text = re.sub(r"[\u201c\u201d\u201e\u2033]", '"', text)
    text = re.sub(r"[\u2010-\u2015\u2212]", "-", text)
    text = re.sub(r"[*_`]", "", text)
    return re.sub(r"\s+", " ", text).lower().strip()


def document_variants(raw):
    """The document's text under each way a line break can split a word."""
    return [
        normalise(raw),
        normalise(re.sub(r"-[ \t]*\n[ \t]*", "", raw)),   # "compi-\nler" -> "compiler"
        normalise(re.sub(r"-[ \t]*\n[ \t]*", "-", raw)),  # "type-\nsafe" -> "type-safe"
    ]


def without_hyphens(text):
    """Normalised text without the hyphens inside its words."""
    return HYPHEN_IN_WORD.sub("", text)


def is_in(part, texts, bare_texts):
    """Whether a part of a quote is in a document, as written or without hyphens."""
    if any(part in text for text in texts):
        return True
    bare = without_hyphens(part)
    return any(bare in text for text in bare_texts)


def prose_of(review):
    """The review with code blocks emptied, and the same number of lines."""
    kept, in_code = [], False
    for line in review.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            kept.append("")
        elif in_code:
            kept.append("")
        else:
            kept.append(INLINE_CODE.sub(
                lambda m: " " * len(m.group()) if HAS_QUOTE_MARK.search(m.group()) else m.group(),
                line))
    return "\n".join(kept)


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("review")
    parser.add_argument("document", nargs="+")
    parser.add_argument("--min", type=int, default=15, dest="min_length",
                        help="shortest quote to check, in characters (default 15)")
    args = parser.parse_args()

    try:
        with open(args.review, encoding="utf-8", errors="replace") as handle:
            prose = prose_of(handle.read())
        texts = []
        for path in args.document:
            with open(path, encoding="utf-8", errors="replace") as handle:
                texts.extend(document_variants(handle.read()))
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    bare_texts = [without_hyphens(text) for text in texts]
    checked, skipped, missing = 0, 0, []
    for match in QUOTED.finditer(prose):
        quote = match.group(1)
        if len(quote) < args.min_length:
            skipped += 1
            continue
        checked += 1
        parts = [normalise(part).strip(" .,;:") for part in ELLIPSIS.split(quote)]
        parts = [part for part in parts if part]
        if not all(is_in(part, texts, bare_texts) for part in parts):
            missing.append((line_of(prose, match.start()), " ".join(quote.split())))

    print(f"{checked - len(missing)} of {checked} quotes found; "
          f"{skipped} shorter than {args.min_length} characters not checked")
    for number, quote in missing:
        print(f'NOT FOUND, review l. {number}: "{quote}"')

    position = 0
    for paragraph in re.split(r"\n[ \t]*\n", prose):
        if paragraph.count('"') % 2:
            print(f"WARNING, review l. {line_of(prose, position + len(paragraph) - len(paragraph.lstrip()))}: "
                  "this paragraph has an odd number of straight quotation marks, so its quotes may be paired wrongly")
        position += len(paragraph)
        gap = re.match(r"\n[ \t]*\n", prose[position:])
        position += len(gap.group()) if gap else 0
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
