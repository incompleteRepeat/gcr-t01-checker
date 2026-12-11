# GCR-T01: estimative language checker

A small command-line linter for analytic drafts. It flags likelihood language that doesn't follow ICD 203, before a product ships.

## Checks

| Rule | Flags | Example |
|---|---|---|
| T01-1 | A hedge that isn't an ICD 203 term | "could," "may," "probably" |
| T01-2 | A likelihood term with no (NN%) after it, or no confidence level | "likely" on its own |
| T01-3 | A probability outside its term's band | "likely (90%)" |

The ICD 203 bands it uses:

| Term | Band |
|---|---|
| almost no chance | 1-5% |
| very unlikely | 5-20% |
| unlikely | 20-45% |
| roughly even chance | 45-55% |
| likely | 55-80% |
| very likely | 80-95% |
| almost certain(ly) | 95-99% |

Band edges count as inside the band. Confidence (low, moderate or high) can sit in the parentheses, as in "likely (70%, moderate)", or in the same sentence, as in "with high confidence".

## Usage

Requires Python 3. No other packages.

    python checker.py path/to/draft.md

Example:

    $ python checker.py examples/sample.txt
    examples/sample.txt:2  [T01-1] "could": not an ICD 203 term. Use an ICD 203 term with (NN%).
    examples/sample.txt:2  [T01-2] "likely": no (NN%) after it.
    ...

It exits with 0 when clean and 1 when anything is flagged. Line numbers point to the start of the paragraph.

## Skips

- Text inside double quotes, since quoted language is reproduced exactly.
- ALL-CAPS words, so the month MAY isn't read as a hedge.
- A YAML front-matter block, and everything from a "Sourcing" heading on.

## Limits (v0.1)

- Sentence splitting is naive: "U.S. Government" splits into two sentences.
- "may" and "could" are flagged in every use, including "could not."
- It checks wording, not judgment. A flag is a question for the writer, not a verdict.

## Tests

    pip install pytest
    pytest

## License

MIT
