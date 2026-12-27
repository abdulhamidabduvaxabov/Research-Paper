# The Gap Between AI Exposure and Reported Workplace Use: Evidence from Uzbekistan

**Research draft · December 2026 · Not peer reviewed**

> **AI disclosure:** The code, calculations and text of this project were generated with AI (ChatGPT). It is shared by Abdulhamid Abduvaxabov as a learning project and should not be read as his independent original research.

📄 [**Read the paper (PDF)**](Uzbekistan_AI_Exposure_Revised.pdf)

## Overview

Some jobs are classified as exposed to artificial intelligence (AI), while many workers report no AI use at work. This project asks:

**How many workers in Uzbekistan could be in both situations at once?**

The published data give each rate separately, so they cannot show the exact number. The paper calculates the lowest and highest values that are consistent with the data (Fréchet bounds, a method of partial identification).

## Main results

Share of workers who are in exposed jobs and report no AI use:

| Occupation | Lowest (%) | Highest (%) |
|---|---:|---:|
| Managers | 0.0 | 11.4 |
| Professionals | 0.0 | 25.9 |
| Technicians and associate professionals | 4.5 | 18.9 |
| Clerical support workers | 55.2 | 72.8 |
| Service and sales workers | 20.1 | 46.3 |
| **All five groups, by occupation** | **16.3** | **37.9** |
| All five groups, pooled | 7.9 | 39.5 |

- Keeping occupations separate makes the range 31.5% narrower than pooling them.
- Clerical support adds the most to the lower bound.
- Service and sales adds the most to the remaining uncertainty.

## Limitations

- The five groups cover only 41.4% of modelled employment in Uzbekistan.
- The data come from different years: exposure from a 2024 survey, AI use from March 2026 and employment from 2025.
- The rates were read from a published chart, not from individual survey records.
- The ranges are not confidence intervals.
- The results do **not** show that any jobs will be lost.

## Data sources

- World Bank (2026), [*Making AI Work: Jobs, Firms, and Productivity*](https://doi.org/10.1596/978-1-4648-2366-4), Figure B2.1.1. Licensed under [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/). Chart values were converted to approximate percentages and combined with employment weights. The World Bank does not endorse this analysis.
- [ILOSTAT](https://ilostat.ilo.org/), modelled employment estimates by occupation.

The full list of references is in the paper and in `sources.csv`.

## Reproduce the results

You need Python 3 with `pandas`, `numpy` and `scipy`.

```bash
cd Uzbekistan_AI_Replication_Revised
pip install pandas numpy scipy
python analyze.py   # main results and sensitivity scenarios
python design.py    # occupation groupings and survey design
python verify.py    # check of the main bounds
python audit.py     # check of all 28 scenarios
```

## Repository contents

| File or folder | Contents |
|---|---|
| `Uzbekistan_AI_Exposure_Revised.pdf` | The paper |
| `Uzbekistan_AI_Replication_Revised/` | Code, data files and LaTeX source |
| `Uzbekistan_AI_Replication_Revised/README.txt` | Technical notes on the data and files |
