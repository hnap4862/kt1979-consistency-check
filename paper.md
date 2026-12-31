# Can 61% choose both modal options?
## A consistency check on Problems 1 and 2 of Kahneman and Tversky (1979)

hnap  |  31 December 2026  |  Review draft v0.1

### Abstract
Kahneman and Tversky report that 82% chose B, 83% chose C and 61% chose both. If all three percentages describe the same 72 respondents, the first two imply at least 47 joint choices, while the third implies 44. If the two samples overlap only partially and the joint percentage uses the entire overlap, at most 64 respondents could have answered both questions. An explicit example attains that bound. The published percentages alone do not identify the source of the discrepancy.

### 1   What the paper reports
Problems 1 and 2 illustrate the certainty effect. In Problem 1, B pays 2,400 for certain. In Problem 2, C offers a 33% chance of 2,500. The alternatives differ by a common change in outcomes across the two questions. Under stable expected utility with u(0) = 0, strictly preferring B requires 0.34 u(2,400) > 0.33 u(2,500). Strictly preferring C reverses that inequality. The number of people making both choices therefore matters.

The original article [1, pp. 265–266] and the reprint [2, p. 20] give 72 responses to each question. The paragraph following Problem 2 gives a joint percentage without separately reporting its denominator. The reprint preserves the same figures.

| Reported choice | Published share | Count if n = 72 |
| --- | --- | --- |
| B in Problem 1 | 82% | 59 |
| C in Problem 2 | 83% | 60 |
| B and C | 61% | 44 |

### 2   A common sample of 72
Assume unweighted counts and rounding to the nearest whole percent throughout. Each count in the table is unique because one response changes the share by more than one percentage point. Let k count respondents choosing both B and C. Inclusion–exclusion gives

**47 = 59 + 60 − 72 ≤ k ≤ min(59, 60) = 59.**

At k = 44 the count choosing neither would be 72 − 59 − 60 + 44 = −3. Thus no table of paired responses fits all three figures. Even without fixing the common sample size, rounding cannot bridge the gap. The two shares imply a joint share of at least 81.5% + 82.5% − 100% = 64%, while a reported 61% permits at most 61.5%.

---
### 3   How much overlap is possible?
Equal sample sizes do not establish identical membership. Suppose each question has 72 distinct respondents and exactly m people answered both. Assume the joint percentage uses all m paired responses. Across the two questions, 13 respondents chose A and 12 chose D. Every paired respondent outside the B–C cell must account for at least one of these 25 responses. Hence k ≥ m − 25.

For k/m to round to 61%, it cannot exceed 0.615. Combining these inequalities gives

**0.385 m ≤ 25, so m ≤ 64.**

The bound is sharp. The following hypothetical table describes 64 paired respondents. Rows indicate the first choice and columns the second.

| Paired responses | C | D | Total |
| --- | --- | --- | --- |
| B | 39 | 12 | 51 |
| A | 13 | 0 | 13 |
| Total | 52 | 12 | 64 |

Add eight respondents who answer only Problem 1 and choose B, and eight others who answer only Problem 2 and choose C. The resulting shares are 59/72, 60/72 and 39/64. They round to 82%, 83% and 61%. This construction would require 80 distinct people. It establishes feasibility only. There is no evidence here that this was the actual design.

### 4   What would settle the question?
The most useful clarification would be the number of respondents who answered both items, the four paired cell counts and the denominator used for 61%. If all 72 responses were paired and the marginal shares are accurate, at least 47/72 (65.28%) chose both modal options. That lower bound still supports the reported majority. It cannot identify the exact percentage or establish which entry, if any, needs correction.

This check concerns one descriptive statistic. It uses no individual records, makes no claim of priority or misconduct and does not test prospect theory as a whole.

### Sources
[1] D. Kahneman and A. Tversky (1979). Prospect Theory: An Analysis of Decision under Risk. Econometrica 47(2), 263–291. DOI 10.2307/1914185.

[2] D. Kahneman and A. Tversky (2000). Same title. In D. Kahneman and A. Tversky (eds.), Choices, Values, and Frames, pp. 17–43. Cambridge University Press.

Drafting and computation assisted by ChatGPT. Independent review pending.
