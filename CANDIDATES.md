# Design notes for the CSV dedupe sprint

Brief in short: entry.txt carries one short Node program (at most
1000 characters) turning each /input/<id>.in into /output/<id>.out:
header once and unchanged, exact duplicate rows removed, first
occurrences keep their order, whole-line comparison, trailing
empty line ignored, output newline-terminated. Judged on
correctness, speed, leanness and clarity.

Shapes weighed:
- Filtering with indexOf for every row: quadratic, hopeless on a
  large input however tidy it looks.
- Streaming line by line with readline: more code and async
  overhead for exactly the same result.
- A regular expression: fragile around commas and quotes, and
  nobody can read it at a glance.
- One pass with a Set of seen lines and a single join at the end:
  linear, lean, and the intent is obvious.

The Set design won. Revision points: the header is seeded through
the same set, so a repeated header row later in the file dedupes
like any other row; an empty input produces an empty output rather
than a stray newline; the trailing empty line from a final newline
is popped before the pass. Final program: 611 characters including
its trailing newline, tested locally under Node.
