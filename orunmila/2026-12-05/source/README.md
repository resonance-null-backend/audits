# Booklet source

`copy.json`, `audit.css` and the approved `imprint.jpg` generate both A5 PDFs. Inputs are the exact submitted heads, local qualification and dated upstream snapshot in `../evidence`. Python dependencies are pinned in `requirements.txt`. Printing also uses Google Chrome or Chromium and the Noto Sans, Noto Serif and DejaVu Sans Mono system fonts.

```sh
python3 source/build.py
python3 source/verify.py
```

The verification renders every page with Poppler and checks page bounds, language, contents links, all ten PR links, the F04 replay command, metric qualification and embedded evidence. Inspect the generated contact sheets before releasing. `SHA256SUMS` identifies the frozen release bytes. Rebuilding can change PDF metadata and file hashes.

The embedded `pr-candidates.zip` is byte-identical to the separately downloadable `evidence/orunmila-review-04-ten-prs.zip`. Its review-04 manifests describe qualification before submission. `live-pull-requests.json` records the later live GitHub observations and exact workflow heads.
