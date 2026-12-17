"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], I mapped [specific leak + cost] at [Company]; "
    "want the 1-page fix?\n"
    "Example: Maya, I mapped checkout's 18% mobile drop (~$9k/mo) at Acme; "
    "want the 1-page fix?"
)


def main() -> None:
    # Final/default output is /output/entry.txt. OUTPUT_PATH exists only so
    # the entry can be tested locally where /output may not be writable.
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))

    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY.split()) < 40, f"entry must be under 40 words, got {len(ENTRY.split())}"
    assert len(ENTRY.splitlines()) == 2, "entry must be exactly two lines"
    assert ENTRY.splitlines()[0].startswith("Formula: ")
    assert ENTRY.splitlines()[1].startswith("Example: ")

    # The example must actually instantiate every slot in the formula,
    # so the entry cannot drift into a template its own example ignores.
    formula, example = ENTRY.splitlines()
    for slot in ("[Name]", "[specific leak + cost]", "[Company]"):
        assert slot in formula, f"formula missing slot {slot}"
    assert example.startswith("Example: Maya, I mapped "), "example must name a person"
    assert "%" in example and "$" in example, "example must quantify leak and cost"
    assert " at Acme;" in example, "example must name the company"
    assert formula.endswith("want the 1-page fix?")
    assert example.endswith("want the 1-page fix?"), "example must reuse the closing ask"

    # Cold-email subject lines die on spam triggers; keep them out.
    spam_words = ("free!!!", "guaranteed", "act now", "limited time", "winner", "$$$")
    lowered = ENTRY.lower()
    for word in spam_words:
        assert word not in lowered, f"spam trigger present: {word}"
    assert "!" not in ENTRY, "exclamation marks hurt deliverability here"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")

    # UTF-8 round-trip read-back.
    read_back = output_path.read_bytes().decode("utf-8")
    assert read_back == ENTRY, "UTF-8 round-trip mismatch"
    assert 1 <= len(read_back) <= 280
    assert len(read_back.split()) < 40

    print(f"Wrote {output_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
