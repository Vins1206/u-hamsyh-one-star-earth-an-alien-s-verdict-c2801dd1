"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Pure standard library. Deterministic: the same review every run.
"""

from pathlib import Path

REVIEW = (
    "The front desk took four hours to check me in, insisted my home "
    "planet does not exist, then charged me for the oxygen. One star; "
    "the view was lovely, the air was billable, and I filed this review "
    "from orbit."
)


def main() -> None:
    # Gate the review before writing it: 1-250 characters, exactly two
    # sentences, no trailing newline so the file holds the text verbatim.
    sentences = [s for s in REVIEW.split(". ") if s.strip()]
    assert 1 <= len(REVIEW) <= 250, f"review is {len(REVIEW)} characters"
    assert len(sentences) == 2, f"review has {len(sentences)} sentences"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")
    print(f"Wrote {len(REVIEW)} characters to {output_path}")


if __name__ == "__main__":
    main()
