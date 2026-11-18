# Reproducing data in "Neuromotor frailty phenotype and fall risk in geriatrics with knee osteoarthritis: a cross-sectional analysis of physical therapy performance and psychometric outcomes" with a random number generator

**Summary**

- All 1,664 numeric cells of the supplementary spreadsheet `Table_1.xlsx` (sheet `RawData`, 13 columns × 128 rows) are reproduced at their printed 2-decimal precision by one NumPy seed-42 normal stream (`np.random.seed(42)`, then `np.random.normal(0, 1, 64)` for each column and group in turn).
- Each 64-draw block is rescaled to sample mean 0 and SD 1, then multiplied by the SD and shifted by the mean that the paper prints for that group in its Tables 1 and 2. That is why the sheet's group means and SDs equal the printed ones.
- The paper presents the sheet as the study data: "The data used for this study are provided in the Supplementary Table 1." It does not mention simulation, a generator or a seed.
- Several values do not fit the scales they are labelled with (for example, non-integer SPPB, FES-I and comorbidity counts, two negative comorbidity values), and the other analyses the paper reports (Tables 3 and 4, several p-values) do not follow from the sheet (see "Supporting observations").

## Paper

Alkhamis BA, Elrefaey BH, Reddy RS, Amin WM, Fayed EM, Albishri JF, Asiri TI, Matiq AA, Fares HM. "Neuromotor frailty phenotype and fall risk in geriatrics with knee osteoarthritis: a cross-sectional analysis of physical therapy performance and psychometric outcomes." *Frontiers in Medicine* 13 (2026), article 1772639. DOI: [10.3389/fmed.2026.1772639](https://doi.org/10.3389/fmed.2026.1772639). Europe PMC: [PMC13050852](https://europepmc.org/article/PMC/PMC13050852).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table or Dataset

`Table_1.xlsx` is the paper's only supplementary file. Its sheet `RawData` has one row per participant (64 `Faller` rows, then 64 `Non-Faller` rows) and 13 numeric columns: Age, BMI, Comorbidities, IPAQ_MET, FES_I, 30s_CST, FSST, Gait_Speed, TUG, TUG_DT, FGA, SPPB, WOMAC. A second sheet, `Metadata`, describes them (for example SPPB: "Short Physical Performance Battery (score out of 12)", Comorbidities: "Number of reported comorbidities", Data Type "Continuous"). The values are transcribed in `Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance.csv`.

What the paper says about these data:

- Abstract (Methods): "In this cross-sectional study, 128 community-dwelling older adults with KOA (64 fallers, 64 non-fallers) completed a battery of PT outcome measures, including the Timed Up and Go Dual Task (TUG-DT), Four Square Step Test (FSST), Falls Efficacy Scale–International (FES-I), Functional Gait Assessment (FGA), Short Physical Performance Battery (SPPB), and others."
- Participants: "Participants were recruited through consecutive sampling, with eligible individuals either referred by attending clinicians or identified during scheduled outpatient consultations between January and June 2024."
- Data analysis: "The data used for this study are provided in the Supplementary Table 1."
- Data availability statement: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary material."
- Generative AI statement: "The author(s) declared that generative AI was not used in the creation of this manuscript."
- Tables 1 and 2 print the group means ± SD of the same 13 variables (n = 64 per group).

## Finding

```python
import numpy as np

N = 64  # participants per group (64 fallers, then 64 non-fallers)

# column: ((faller mean, SD), (non-faller mean, SD)) as printed in Tables 1 and 2
printed = {
    "Age":           ((74.21, 5.34),     (71.13, 4.76)),      # Table 1
    "BMI":           ((29.83, 4.12),     (27.56, 3.77)),      # Table 1
    "Comorbidities": ((2.18, 1.01),      (1.67, 0.88)),       # Table 1
    "IPAQ_MET":      ((1020.45, 345.18), (1213.67, 389.26)),  # Table 1
    "FES_I":         ((32.45, 5.89),     (26.71, 4.94)),      # Table 1
    "30s_CST":       ((10.38, 2.71),     (12.75, 2.93)),      # Table 2
    "FSST":          ((15.62, 4.85),     (12.08, 3.91)),      # Table 2
    "Gait_Speed":    ((0.83, 0.18),      (1.07, 0.21)),       # Table 2
    "TUG":           ((13.48, 2.95),     (10.87, 2.46)),      # Table 2
    "TUG_DT":        ((17.90, 3.42),     (13.42, 3.10)),      # Table 2
    "FGA":           ((16.45, 4.16),     (20.71, 3.87)),      # Table 2
    "SPPB":          ((6.83, 1.42),      (8.75, 1.64)),       # Table 2
    "WOMAC":         ((59.37, 10.34),    (46.23, 9.78)),      # Table 2
}

np.random.seed(42)                              # one seed, 1,664 draws in order
sheet = {}
for column, groups in printed.items():          # the 13 sheet columns, left to right
    parts = []
    for mean, sd in groups:                     # fallers, then non-fallers
        x = np.random.normal(0, 1, N)
        x = (x - x.mean()) / x.std(ddof=1)      # sample mean 0, sample SD 1
        parts.append(np.round(mean + sd * x, 2))  # the 64 sheet values of this column and group
    sheet[column] = np.concatenate(parts)       # 128 rows: 64 Faller, then 64 Non-Faller

for column, values in sheet.items():
    print(column, values)
```

- **Stream positions.** The 26 blocks of 64 are consecutive: positions 0–63 are the Age fallers, 64–127 the Age non-fallers, 128–191 the BMI fallers, and so on to 1600–1663 (WOMAC non-fallers). One seed, 1,664 draws, no gaps.
- **Distribution.** Standard normal draws, rescaled per block. The resulting sample statistics are exactly the printed ones, so no mean or SD fitted to the sheet is needed: the inputs are the figures printed in the paper.
- **Rounding.** Every value is `round(generated, 2)`. The largest |published − generated| is 0.005 to the displayed precision, the rounding half-step.
- **No other draws.** The `Group` labels are fixed (64 + 64). The paper's categorical rows (sex, Kellgren–Lawrence grade, medication use and so on) are not in the sheet.
- **Disclosure.** The paper does not say the values were simulated or generated.

Run `python replay.py`. It prints:

```
1664 of 1664 published cells reproduced (13 columns x 2 groups x 64 rows; generated rounded to 2 decimals equals the sheet value).
```

and writes `compare.csv` (`<column>_published`, `<column>_generated` as the exact float, `<column>_diff`).

## Published vs generated values

First three and last row of each group; 8 of the 13 columns are shown, all are in `compare.csv`. Generated values are rounded to 2 decimals.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">BMI</th><th colspan="2">IPAQ_MET</th><th colspan="2">FES_I</th><th colspan="2">FSST</th><th colspan="2">Gait_Speed</th><th colspan="2">TUG_DT</th><th colspan="2">WOMAC</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>Faller</td><td>78.31</td><td>78.31</td><td>30.10</td><td>30.10</td><td>765.78</td><td>765.78</td><td>32.19</td><td>32.19</td><td>11.55</td><td>11.55</td><td>0.78</td><td>0.78</td><td>15.87</td><td>15.87</td><td>65.98</td><td>65.98</td></tr>
<tr><td>3</td><td>Faller</td><td>74.53</td><td>74.53</td><td>27.42</td><td>27.42</td><td>1054.85</td><td>1054.85</td><td>28.10</td><td>28.10</td><td>25.01</td><td>25.01</td><td>0.84</td><td>0.84</td><td>13.71</td><td>13.71</td><td>55.75</td><td>55.75</td></tr>
<tr><td>4</td><td>Faller</td><td>79.20</td><td>79.20</td><td>22.78</td><td>22.78</td><td>1115.67</td><td>1115.67</td><td>30.12</td><td>30.12</td><td>18.91</td><td>18.91</td><td>1.05</td><td>1.05</td><td>23.10</td><td>23.10</td><td>49.53</td><td>49.53</td></tr>
<tr><td>65</td><td>Faller</td><td>68.23</td><td>68.23</td><td>33.45</td><td>33.45</td><td>708.34</td><td>708.34</td><td>20.11</td><td>20.11</td><td>9.94</td><td>9.94</td><td>0.90</td><td>0.90</td><td>21.85</td><td>21.85</td><td>53.84</td><td>53.84</td></tr>
<tr><td>66</td><td>Non-Faller</td><td>74.76</td><td>74.76</td><td>27.98</td><td>27.98</td><td>1053.51</td><td>1053.51</td><td>27.33</td><td>27.33</td><td>6.79</td><td>6.79</td><td>1.18</td><td>1.18</td><td>11.09</td><td>11.09</td><td>42.59</td><td>42.59</td></tr>
<tr><td>67</td><td>Non-Faller</td><td>77.39</td><td>77.39</td><td>22.88</td><td>22.88</td><td>846.44</td><td>846.44</td><td>29.97</td><td>29.97</td><td>7.76</td><td>7.76</td><td>1.32</td><td>1.32</td><td>13.98</td><td>13.98</td><td>57.68</td><td>57.68</td></tr>
<tr><td>68</td><td>Non-Faller</td><td>70.49</td><td>70.49</td><td>27.83</td><td>27.83</td><td>1224.83</td><td>1224.83</td><td>18.87</td><td>18.87</td><td>10.76</td><td>10.76</td><td>1.09</td><td>1.09</td><td>10.60</td><td>10.60</td><td>38.10</td><td>38.10</td></tr>
<tr><td>129</td><td>Non-Faller</td><td>68.10</td><td>68.10</td><td>25.54</td><td>25.54</td><td>1229.55</td><td>1229.55</td><td>19.78</td><td>19.78</td><td>13.57</td><td>13.57</td><td>1.50</td><td>1.50</td><td>12.19</td><td>12.19</td><td>38.47</td><td>38.47</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Summaries.** The sheet's 26 group means and SDs equal the printed Table 1 / Table 2 values to the printed decimals (26 of 26). Because each block is rescaled to its target, this is expected under the recipe.
2. **p-values.** Independent t-tests recomputed from the sheet agree with the printed p-values for 7 of 13 variables: the six printed as "<0.001" and FES-I (0.000). They differ for Age (recomputed 0.0008, printed 0.002), BMI (0.0015, 0.005), Comorbidities (0.0028, 0.001), IPAQ (0.0036, 0.029), 30-s chair stand (5.4e-06, 0.001) and FSST (1.3e-05, 0.003). Welch tests give the same picture.
3. **Value pattern.** All values have at most 2 decimals. Comorbidities ("Number of reported comorbidities") has 128 of 128 non-integer values and 2 negative ones (minimum −1.36). FES-I has 127 of 128 non-integer values, FGA 128, SPPB 128, WOMAC 127, 30-s chair-stand repetitions 128. One SPPB value is 12.49 on a scale "out of 12".
4. **Correlations.** The 13 columns are nearly uncorrelated within each group: median |r| is 0.085 (fallers) and 0.080 (non-fallers), maximum 0.335 and 0.307. FSST vs TUG_DT, which Table 4 places on one factor with loadings 0.78 and 0.74, has r = −0.029 (fallers) and −0.091 (non-fallers).
5. **Table 3.** Refitting the logistic regression (FSST, TUG_DT, FES_I, SPPB, FGA → fall status) on the sheet gives odds ratios 1.48, 1.97, 1.25, 0.19, 0.68 and Nagelkerke R² = 0.875; the paper prints 1.21, 1.35, 1.11, 0.82, 0.88 and R² = 0.47.
6. **Table 4.** PCA with varimax on the sheet's 7 variables gives a first-three-component share of 0.60 and largest loadings of 0.42–0.86; the printed loadings are 0.70–0.87. For example FGA: 0.42 recomputed, 0.81 printed.
7. **The rescaling step matters.** Without it (`mean + SD * z` on raw draws) only 15 of 1,664 cells equal the sheet; with it, 1,664. Raw 64-draw blocks have sample means up to 0.29 from 0 and SDs up to 0.13 from 1.

## Not explained

- How the generated sheet relates to the other results. The recomputed regression and PCA (observations 5–6) and 6 of 13 p-values (observation 2) differ from the printed ones, so Tables 3 and 4 and part of Tables 1 and 2 are not reproduced from the sheet. The values may have come from a different dataset, a different analysis (e.g. covariate adjustment) or other software settings; this repository does not decide.
- The categorical rows of Table 1 (sex, Kellgren–Lawrence grade, polypharmacy, fall history, assistive device, pain medication) and the ROC/adjusted models: no row-level data are in the sheet, so they cannot be checked.
- The `Group` column and row order carry no draws; they are not reproduced by a generator.
- Why the sheet's non-integer, negative and out-of-range values (observation 3) appear in variables that the paper describes as counts and scores.

## Open checks

- Whether the authors hold a different, row-level dataset behind Tables 1–4 (not available here).
- No earlier version (thesis, preprint, conference paper) was searched for beyond the paper and its supplement.
- Whether SPSS 24 settings (varimax normalisation, regression coding) change observations 5–6; differences of this size are unlikely to come from settings alone.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

Same research group (Program of Physical Therapy / Medical Rehabilitation Sciences, King Khalid University; names and affiliations match). Listed for the overlap only; no common cause is claimed. Repositories in the GitHub organisation `Metascience-Observatory-Reproductions`:

- `Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition` (Alkhamis et al. 2025); shared authors Alkhamis, Elrefaey, Reddy.
- `Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults` (Reddy et al. 2024); shared authors Reddy, Alkhamis, Elrefaey.
- `PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data` (Alkhamis et al. 2024); shared authors Alkhamis, Reddy, Elrefaey.
- `J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception` (Alkhamis et al. 2025); shared authors Alkhamis, Elrefaey, Reddy.
- `Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway` (Kardm et al. 2025); shared authors Alkhamis, Reddy.
- `Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception` (Kandakurti et al. 2025); shared authors Reddy, Alkhamis.
- `Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests` (Alhefzi et al. 2026); shared authors Reddy, Alkhamis.
- `Frontiers-in-Medicine-2026-PMC13079371-10.3389--fmed.2026.1743180-rotator-cuff-physical-therapy` (Raizah et al. 2026); shared authors Reddy, Alkhamis.
- `PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm` (Reddy et al. 2024); shared authors Reddy, Alkhamis.
- `PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain` (Reddy et al. 2025); shared authors Reddy, Alkhamis.
- `J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception` (ALMohiza et al. 2025); shared authors Reddy.
- `J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy` (Alqahtani et al. 2025); shared authors Reddy.
- `PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia` (Anand et al. 2025); shared authors Reddy.
- `Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data` (Koura et al. 2026); shared authors Reddy.
- `Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism` (Reddy et al. 2025); shared authors Reddy.
- `Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance` (Koura et al. 2025); shared authors Reddy.
- `Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics` (Alshahrani et al. 2025); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. 2025, "Translational insights into pain mechanisms and balance impairments in aging: a cross-sectional study", Front. Aging Neurosci., doi:10.3389/fnagi.2025.1656854; shared author Reddy (affiliation not checked).
- Related flagged paper (no reproduction repo yet): Kardm et al. 2026, "Whole-body biomechanical and lifestyle predictors of pediatric musculoskeletal pain: a multi-center cross-sectional study", Front. Public Health, doi:10.3389/fpubh.2026.1689311; shared author Reddy.

## Technical notes

- `np.random.normal(0, 1, 64)` after `np.random.seed(42)` is the legacy `RandomState` polar (Marsaglia) normal generator, which produces normals in pairs and caches the second; 64 is even, so every block starts on a pair boundary and the 26 blocks are exactly the consecutive stream positions 0–1663 of `numpy_legacy:normal`.
- The screen found each block as an affine fit `value = a + b * z` with the stream's own `z` (for example Age fallers `75.349 + 5.9521 * z`). Those `a`, `b` are not round because the rescaling step: `b = SD / std(z, ddof=1)` and `a = mean − b * mean(z)`. The replay kit below uses those fits, and its `FES_I` non-faller block is labelled `ceil()`; with the exact recipe above every cell, including that block, is `round(·, 2)`.
- `replay.py` regenerates all 1,664 values from the printed Table 1/2 means and SDs and the seed alone. It reads the transcribed sheet only to compare.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [RawData], column 'Age' | `np.random.seed(42)`, then `np.random.normal(75.349, 5.9521, 64)` | — | 0–63 | 64 of 64 |
| F1B2 | Table_1.xlsx [RawData], column 'Age' | `np.random.seed(42)`, then `np.random.normal(70.8398, 4.8304, 128)` | — | 64–127 | 64 of 64 |
| F1B3 | Table_1.xlsx [RawData], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(29.6546, 4.4356, 192)` | — | 128–191 | 64 of 64 |
| F1B4 | Table_1.xlsx [RawData], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(27.229, 3.492, 256)` | — | 192–255 | 64 of 64 |
| F1B5 | Table_1.xlsx [RawData], column 'Comorbidities' | `np.random.seed(42)`, then `np.random.normal(2.11894, 1.07369, 320)` | — | 256–319 | 64 of 64 |
| F1B6 | Table_1.xlsx [RawData], column 'Comorbidities' | `np.random.seed(42)`, then `np.random.normal(1.6447, 0.9907, 384)` | — | 320–383 | 64 of 64 |
| F1B7 | Table_1.xlsx [RawData], column 'IPAQ_MET' | `np.random.seed(42)`, then `np.random.normal(1007.054, 317.823, 448)` | — | 384–447 | 64 of 64 |
| F1B8 | Table_1.xlsx [RawData], column 'IPAQ_MET' | `np.random.seed(42)`, then `np.random.normal(1248.6305, 379.7029, 512)` | — | 448–511 | 64 of 64 |
| F1B9 | Table_1.xlsx [RawData], column 'FES_I' | `np.random.seed(42)`, then `np.random.normal(33.6544, 6.1244, 576)` | — | 512–575 | 64 of 64 |
| F1B10 | Table_1.xlsx [RawData], column 'FES_I' | `np.random.seed(42)`, then `np.random.normal(26.1616, 4.9326, 640)` | — | 576–639 | 64 of 64 |
| F1B11 | Table_1.xlsx [RawData], column '30s_CST' | `np.random.seed(42)`, then `np.random.normal(10.544, 2.605, 704)` | — | 640–703 | 64 of 64 |
| F1B12 | Table_1.xlsx [RawData], column '30s_CST' | `np.random.seed(42)`, then `np.random.normal(12.8347, 2.8135, 768)` | — | 704–767 | 64 of 64 |
| F1B13 | Table_1.xlsx [RawData], column 'FSST' | `np.random.seed(42)`, then `np.random.normal(15.007, 5.519, 832)` | — | 768–831 | 64 of 64 |
| F1B14 | Table_1.xlsx [RawData], column 'FSST' | `np.random.seed(42)`, then `np.random.normal(10.9072, 4.1049, 896)` | — | 832–895 | 64 of 64 |
| F1B15 | Table_1.xlsx [RawData], column 'Gait_Speed' | `np.random.seed(42)`, then `np.random.normal(0.812, 0.196, 960)` | — | 896–959 | 64 of 64 |
| F1B16 | Table_1.xlsx [RawData], column 'Gait_Speed' | `np.random.seed(42)`, then `np.random.normal(1.044, 0.211, 1024)` | — | 960–1023 | 64 of 64 |
| F1B17 | Table_1.xlsx [RawData], column 'TUG' | `np.random.seed(42)`, then `np.random.normal(13.2469, 2.9454, 1088)` | — | 1024–1087 | 64 of 64 |
| F1B18 | Table_1.xlsx [RawData], column 'TUG' | `np.random.seed(42)`, then `np.random.normal(10.5112, 2.4097, 1152)` | — | 1088–1151 | 64 of 64 |
| F1B19 | Table_1.xlsx [RawData], column 'TUG_DT' | `np.random.seed(42)`, then `np.random.normal(17.8988, 3.1687, 1216)` | — | 1152–1215 | 64 of 64 |
| F1B20 | Table_1.xlsx [RawData], column 'TUG_DT' | `np.random.seed(42)`, then `np.random.normal(13.1316, 3.0341, 1280)` | — | 1216–1279 | 64 of 64 |
| F1B21 | Table_1.xlsx [RawData], column 'FGA' | `np.random.seed(42)`, then `np.random.normal(16.328, 4.769, 1344)` | — | 1280–1343 | 64 of 64 |
| F1B22 | Table_1.xlsx [RawData], column 'FGA' | `np.random.seed(42)`, then `np.random.normal(20.905, 3.508, 1408)` | — | 1344–1407 | 64 of 64 |
| F1B23 | Table_1.xlsx [RawData], column 'SPPB' | `np.random.seed(42)`, then `np.random.normal(6.4426, 1.4976, 1472)` | — | 1408–1471 | 64 of 64 |
| F1B24 | Table_1.xlsx [RawData], column 'SPPB' | `np.random.seed(42)`, then `np.random.normal(8.541, 1.5444, 1536)` | — | 1472–1535 | 64 of 64 |
| F1B25 | Table_1.xlsx [RawData], column 'WOMAC' | `np.random.seed(42)`, then `np.random.normal(60.959, 9.773, 1600)` | — | 1536–1599 | 64 of 64 |
| F1B26 | Table_1.xlsx [RawData], column 'WOMAC' | `np.random.seed(42)`, then `np.random.normal(44.357, 9.688, 1664)` | — | 1600–1663 | 64 of 64 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance.csv` | the sheet `RawData` of `Table_1.xlsx`, transcribed (row = spreadsheet row) |
| `replay.py` | NumPy-only regeneration of all 1,664 cells; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | summaries, p-values, value pattern, correlations, Table 3 / Table 4 refits, effect of the rescaling step |
| `compare.csv` | published, generated (exact float) and diff for every cell |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was received for this work and/or its publication. This project was supported by Deanship of Research and Graduate Studies, King Khalid University, Project No. GRP/74/46."
