# Booklet source

Both A5 booklets use the same captured pull requests and verification record. Build locally with Python 3, Playwright, Chromium or Chrome, PyMuPDF, Noto Serif, Noto Sans and DejaVu Sans Mono.

From the report directory:

```sh
python3 -B source/build.py
```

Use `python3 -B source/build.py --merge-update` to build the separate cover-update edition from `evidence/upstream-merges.json`. Its cover shows the 4 December merge status. The dated capture inside remains the evidence observed on 3 December.

The builder checks page bounds, the contents destinations, and the pull request, diff and commit links for all eleven findings in both languages. The two JSON evidence records are the source for revision, submission state and verification counts.
