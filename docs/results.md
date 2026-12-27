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
5. **Errors in the source table.** See the update below.

# Update: values checked against the original papers

Made AFTER seeing the first result, so this is a correction, not a second blind test. The rules and scoring script are unchanged. 41 of 55 values were read from the original papers (`data/original_values.csv`). Six of them differ from Table A1 by 110 to 190 keV: Y-104, Mo-112, Tc-115, Ag-95, Ce-152, Ce-153. The offset is 1.139 keV per nucleon in five of them and 1.147 in Ag-95, so it looks like a unit conversion slip (`analysis/table_errors.py`). The exact cause is not known.

| Prediction | Table A1 as printed | Corrected |
|---|---|---|
| H1: within 1 sigma | 44 of 55 (80%) | 44 of 55 (80%) |
| H2: region heavier | 9 of 11, p = 0.033 | 11 of 11, p = 0.0005 |
| H3: gain from correction | 52 keV [-29, +114] | 75 keV [+16, +123] |

Stress tests on H2:

- Without Ce-154 and Zr-106, seen beforehand: 9 of 9, p = 0.002.
- Every value in the region has now been checked against its original paper.
- Using an older Tc-115 value (-56320 +/- 316 keV, quoted in PRC 109, 035806): 10 of 11, p = 0.006. The H3 interval then includes zero again (-16 to +112).

Remaining weak points:

- The region has only 11 nuclei from 8 elements, and neighbours are not independent.
- The signs of Mo-112, In-133 and Tc-115 are uncertain given their measurement errors.
- H3 depends on the Tc-115 value, whose error is 874 keV.
- All sign changes from the correction went in the direction of H2. The originals were checked for every accessible value, not only for these.
- Ir-165 is still marked as an estimate in its own source paper, so it should not count as measured. Without it H1 is 44 of 54 (81%).

## To do

- Read Radiat. Phys. Chem. 244, 113697 (2026) before claiming novelty.
- Check the other 14 values, all outside the region: As-88 and As-89 (PRC 109, 035804); Ge-62, As-64, Se-66, Kr-70 (PRL 130, 192501); Sn-103 to Cs-112 (PRC 107, 014304); Ga-60 (arXiv 2111.12788).
- Consider telling the authors of arXiv 2505.09914 about the offsets.
- Citation search in INSPIRE and Google Scholar.
