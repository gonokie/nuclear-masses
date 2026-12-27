# Test rules, fixed before opening the test data

Written 2026-12-27. Scoring script: `analysis/masses.py`.

## Question

The Atomic Mass Evaluation (AME) gives estimated masses, marked `#`, for nuclei that nobody has measured. Do later measurements land where the estimates and their quoted errors said they would?

## Already seen

The AME2003, 2012, 2016 and 2020 tables were compared before these rules were written. The region below was picked after looking at that comparison, so nothing from those tables counts as confirmation.

Known about the test data in advance:
- Qu et al. (arXiv 2505.09914) list 296 masses measured in 2021-2024. 55 were estimates in AME2020. Of those, 5 differ by more than 200 keV with error bars that don't overlap.
- A Canadian Penning Trap paper (arXiv 2411.06310) says four nuclei came out less bound than AME2020 estimated: Ce-152, Ce-153, Pr-156, Pr-157. They are left out of H2 and H3, and reported separately.

No individual masses from the Qu et al. table have been looked at.

## Test data

1. Table A1 of arXiv 2505.09914, every nuclide marked `#` in AME2020. If one nuclide has several new values, use the one with the smallest error.
2. The next full AME, when it is released. Same rules, reported separately.

## Definitions

- Shift = measured mass excess minus estimated mass excess, in keV. Positive means heavier (less bound).
- z = shift / sqrt(quoted error squared + measurement error squared).
- Region: mass number 101 to 160, with Z below the most stable Z, taken as the integer closest to A / (1.98 + 0.0155 A^(2/3)).

## Predictions

- **H1, error bars are fair overall.** Between 60% and 85% of all test nuclei have |z| <= 1.
- **H2, estimates in the region are too light.** More than half come out heavier. One-sided sign test, threshold p < 0.05.
- **H3, a simple correction helps.** Add 0.57 times the quoted error to each estimate in the region. 0.57 is the median shift/error in both the 2012 and 2016 tables. It counts as a success if the mean absolute error falls and the 95% bootstrap interval, resampled by element, stays above zero.

## Reading the result

- A missed threshold in H2 or H3 is reported as not confirmed. The region and the 0.57 will not be changed afterwards.
- H2 is likely to be underpowered. If the true rate is 68% heavier (17 of 25 in the 2012 and 2016 tables), the chance of passing is about 12% with 10 nuclei, 34% with 20, and 72% with 40.
- The sign test treats nuclei as independent. Neighbours are not really independent, so the number of elements is always given too.
- Any analysis not listed here is labelled exploratory.
