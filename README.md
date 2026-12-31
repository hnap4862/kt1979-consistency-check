# Can 61% choose both modal options?

A short consistency check on Problems 1 and 2 of Kahneman and Tversky (1979), by hnap (31 December 2026; review draft v0.1).

- [Research note (PDF)](KT1979-note.pdf)
- [Markdown source](paper.md)
- [Exact integer verification](verify.py)

## Scope and result

Under the assumption that the three printed percentages use the same 72 unweighted respondents, the implied joint count of 44 contradicts the minimum feasible count of 47. If the two sets of 72 respondents are not identical and the joint percentage uses the entire overlap, at most 64 respondents could have answered both questions. The example in the note demonstrates mathematical feasibility, not the actual experimental design. No participant-level data are included, and no conclusion about misconduct, priority or the validity of prospect theory as a whole is intended.

## Sources

- [1979 original article, pp. 265–266](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf) — [DOI 10.2307/1914185](https://doi.org/10.2307/1914185).
- [2000 reprint in Choices, Values, and Frames, p. 20](https://api.pageplace.de/preview/DT0400.9781107595682_A24418224/preview-9781107595682_A24418224.pdf), which reproduces the same figures.
- [Mongin (2019), The Allais paradox: what it became, what it really was, what it now suggests to us](https://people.hec.edu/mongin/wp-content/uploads/sites/36/2019/02/A71-Mongin-Allais-Paradox-EconPhil.pdf), footnote 22, also repeats the figures. This is not a correction.

## Reproduce

Run `python3 verify.py` (Python 3, assertions enabled; no packages or network needed). The script enumerates feasible paired tables using exact integer arithmetic. A PDF can be rebuilt using `python3 build.py` with ReportLab and DejaVu fonts on Debian.

## Review status

AI-assisted drafting and computation are disclosed in the note. A separate AI-assisted check on 31 December 2026 verified the original and reprint figures, the inclusion–exclusion argument, the partial-overlap bound and witness, and independently ran the supplied verification script. No independent human expert review has been obtained. The sample memberships, joint denominator, and original individual records remain unverified. No claim of novelty is made.
