# Results of the 2021-2024 test

Rules: `docs/preregistration.md` (commit 5af3f90, made before the data was opened).
Data: Table A1 of arXiv 2505.09914v2, 55 nuclei that were estimates in AME2020.

| Prediction | Result | Verdict |
|---|---|---|
| H1: 60 to 85% within 1 sigma | 44 of 55 (80%). 1 of 55 beyond 2 sigma | Confirmed |
| H2: more than half of the region heavier | 9 of 11, one-sided p = 0.033 | Passed as written, but not a clean pass (below) |
| H3: adding 0.57 sigma helps | Mean absolute error falls by 52 keV, 95% interval -29 to +114 | Not confirmed |

## Deviations and problems

1. **H2 was not fully blind.** Ce-154 and Zr-106 had appeared in search results before the rules were written, and were not listed as known. Without them: 7 of 9, p = 0.090.
2. **H2 is fragile.** Dropping any one of the nine heavier nuclei also moves p above 0.05 (8 of 10, p = 0.055). The 11 nuclei cover only 8 elements.
3. **Wrong citation in the rules.** The statement that Ce-152, Ce-153, Pr-156 and Pr-157 are less bound than estimated comes from OSTI 1969364, not arXiv 2411.06310.
4. **Linked nuclei.** Several proton-rich nuclei share a +54 keV shift, which looks like one measurement passed along alpha-decay chains. Counting each apparent chain once: 45 nuclei, 76% within 1 sigma. H1 still holds. The grouping was inferred from the numbers and still has to be checked against the sources.
5. **Typos in the source table.** Some rows do not add up internally. Zr-106 was checked against arXiv 2402.12107 and its new value is right (+167 keV), though the quoted error is 43 keV instead of 4.3. For Ce-152 the table gives a lighter mass than estimated, while the original paper says it is heavier. Ce-152 is not in H2 or H3.

## To do

- Check all 55 values against the original papers.
- Citation search in INSPIRE and Google Scholar.
