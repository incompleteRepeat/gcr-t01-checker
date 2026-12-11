# checker.py flags estimative language that breaks ICD 203 / house rules.
# usage: python checker.py DRAFT.md

import re
import sys

from terms import BANDS, CONFIDENCE, HEDGES

# Longest first so "almost certainly" isn't cut to "almost certain".
TERMS_LONGEST_FIRST = sorted(BANDS, key=len, reverse=True)
TERM_PATTERN = re.compile(r"\b(" + "|".join(TERMS_LONGEST_FIRST) + r")\b")

PAREN_PATTERN = re.compile(r"\s*\((\d+)%\s*,?\s*([^)]*)\)")


def read_paragraphs(path):
    """Return a list of (line_number, text), one per paragraph, before Sourcing."""
    paragraphs = []
    current = []
    start = 0
    in_front_matter = False
    with open (path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            stripped = line.strip()
            if number == 1 and stripped == "---":
                in_front_matter = True
                continue
            if in_front_matter:
                if stripped == "---":
                    in_front_matter = False
                continue
            if stripped.startswith("#") and "sourcing" in stripped.lower():
                break
            if stripped == "":
                if current:
                    paragraphs.append((start, " ". join(current)))
                    current = []
            else:
                if not current:
                    start = number
                current.append(stripped)
    if current:
        paragraphs.append((start, " ".join(current)))
    return paragraphs


def split_sentences(text):
    """Split after . ? or ! when the next word starts with a capital letter."""
    return re.split(r"(?<=[.?!])\s+(?=[A-Z])", text)

def check_hedges(sentence):
    """T01-1: flag banned hedges. Skips quoted text and ALL-CAPS words (MAY 2027)."""
    findings = []
    unquoted = re.sub(r"[\"“][^\"”]*[\"”]", "", sentence)
    for word in re.findall(r"[A-Za-z]+", unquoted):
        if word.isupper():
            continue
        if word.lower() in HEDGES:
            suggestion = HEDGES[word.lower()]
            findings.append(("T01-1", f'"{word}": not an ICD 203 term. Use {suggestion}.'))
    return findings


def check_terms(sentence):
    """T01-2 and T01-3: each term needs (NN%), a confidence level, and NN in its band."""
    findings = []
    lowered = sentence.lower()
    for match in TERM_PATTERN.finditer(lowered):
        term = match.group (1)
        paren = PAREN_PATTERN.match(lowered, match.end())
        if paren is None:
            findings.append(("T01-2", f'"{term}": no (NN%) after it.'))
            continue
        number = int(paren.group(1))
        rest = paren.group(2)
        in_paren = any(level in rest.split() for level in CONFIDENCE)
        in_sentence = re.search(r"\b(low|moderate|high) confidence\b", lowered)
        if not in_paren and not in_sentence:
            findings.append(("T01-2", f'"{term} ({number}%)": no confidence level.'))

        bottom, top = BANDS[term]
        if not bottom <= number <= top:
            findings.append(("T01-3", f'"{term} ({number}%)": {number}% is outside {term} ({bottom}-{top}%).'))
    return findings


def check_text(paragraphs):
    """Run every check on every sentence. Returns (line, rule, message) tuples."""
    results = []
    for line, text in paragraphs:
        text = text.replace("*", "")
        for sentence in split_sentences(text):
            for rule, message in check_hedges(sentence) + check_terms(sentence):
                results.append((line, rule, message))
    return results


def main():
    if len(sys.argv) !=2:
        print("Usage: python checker.py DRAFT.md")
        return 2
    path = sys.argv[1]
    results = check_text(read_paragraphs(path))
    for line, rule, message in results:
        print(f"{path}:{line}  [{rule}] {message}")
    print(f"{len(results)} findings.")
    return 1 if results else 0


if __name__ == "__main__":
    sys.exit(main())

