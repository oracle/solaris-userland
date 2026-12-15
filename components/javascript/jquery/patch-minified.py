#!/usr/bin/python3
#
# Copyright (c) 2026, Oracle and/or its affiliates.
#

"""Apply the selector fixes to the pinned jQuery 3.7.1 minified build."""

from pathlib import Path
import sys


# These are exact strings from the release artifact, not Python regexes.
# In this artifact, ge holds the CSS whitespace pattern.
HEX = (
    r'(?:\\\\[\\da-fA-F]{1,6}"+ge+"?|\\\\[^\\r\\n\\f]|[\\w-]',
    r'(?:\\\\[\\da-fA-F]{6}"+ge+"?|'
    r'\\\\[\\da-fA-F]{1,5}(?![\\da-fA-F])"+ge+"?|'
    r'\\\\[^\\da-fA-F\\r\\n\\f]|[\\w-]',
)

TRIM = (
    r'new RegExp("^"+ge+"+|((?:^|[^\\\\])(?:\\\\.)*)"+ge+"+$","g")',
    r'new RegExp("^"+ge+"+|"+ge+"+$|(\\\\[\\s\\S])","g")',
)


def main():
    path = Path(sys.argv[1])
    contents = path.read_text(encoding="utf-8")
    replacements = {"hex escapes": HEX, "trailing whitespace": TRIM}
    # Reject source drift rather than shipping an unpatched minified file.
    for label, (before, _) in replacements.items():
        count = contents.count(before)
        if count != 1:
            sys.exit(f"{path}: expected one {label} fragment, found {count}")

    for before, after in replacements.values():
        contents = contents.replace(before, after)
    path.write_text(contents, encoding="utf-8")


if __name__ == "__main__":
    main()
