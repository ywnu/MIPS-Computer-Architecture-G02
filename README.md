# MARS Test Evidence — Group 02

This branch contains cleaned screenshots captured from the group's MARS 4.5 console runs.

## Test evidence

| Image | Inputs (x, y, z) | Observed output |
|---|---|---|
| [Test_01_Normal.png](report-assets/Test_01_Normal.png) | (4, 6, 2) | f = 7, W = 2 |
| [Test_02_Alternate.png](report-assets/Test_02_Alternate.png) | (3, 4, 2) | f = 4, W = 0 |
| [Test_03_Zero_X.png](report-assets/Test_03_Zero_X.png) | (0, 6, 2) | f not calculated; W = 2 |
| [Test_04_Zero_Z.png](report-assets/Test_04_Zero_Z.png) | (4, 6, 0) | f not calculated; W = 0 |

All four images show actual MARS Run I/O output. They were cropped for readability; output values were not edited.

## Important
- These are runtime console screenshots, not Text Segment screenshots of machine-code encodings.
- The instruction list in the encoding document is provisional unless checked against the exact instructor assignment sheet.
- The integrated program source is `main.asm` on branch `main`.
- Student names, IDs, and instructor details must be confirmed by the team; do not invent them.

See [CLAUDE_REPORT_PROMPT.md](CLAUDE_REPORT_PROMPT.md) for the Word-report brief.
