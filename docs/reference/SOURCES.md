# Reference documents

The PDFs are not tracked in git (`docs/reference/*.pdf` is ignored). Fetch them
with `python scripts/download_reference.py`.

| Title | Version | Date | URL | Stated terms |
|---|---|---|---|---|
| Argo user's manual | 3.44.0 | 2025-07-09 (cover: July 10th 2025) | https://archimer.ifremer.fr/doc/00187/29825/120885.pdf (record: https://archimer.ifremer.fr/doc/00187/29825, DOI 10.13155/29825) | Archimer record shows CC BY 4.0 |
| Argo Quality Control Manual for CTD and Trajectory Data | 3.10 | Archimer lists 2026-10; cover says 10 December 2026 | https://archimer.ifremer.fr/doc/00228/33951/32470.pdf (record: https://archimer.ifremer.fr/doc/00228/33951, DOI 10.13155/33951) | None stated on the record page |

Because the QC manual states no licence, no PDF is redistributed in this repo.
Cite both documents using the DOIs above.

| File | Pages | SHA-256 |
|---|---|---|
| argo-users-manual-v3.44.0.pdf | 99 | 03012315be2f1fd9814c083268e630981ccc94ec2728adb3b24256e3758dabf1 |
| argo-qc-manual-ctd-traj-v3.10.pdf | 120 | e8670c36adfe20f18069c902004a574e7ea6b10d298e6f35794412245e8fe2ff |

## Derived file: rag3/figures.json

`rag3/figures.json` is a hand transcription of the figure labels on pages 59
(salinity sensor drift and offset QC procedures flowchart) and 70 (decision tree
for treating salinity sensor drift) of the Argo Quality Control Manual for CTD
and Trajectory Data, version 3.10 (DOI 10.13155/33951). Both pages are single
images with no text layer. Page 59 is partly best effort: its faded boxes were
hard to read. Check against the PDF before quoting it.
