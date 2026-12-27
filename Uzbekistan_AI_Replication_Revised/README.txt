The Gap Between AI Exposure and Reported Workplace Use: Evidence from Uzbekistan
Research draft, 27 December 2026. No respondent records or scraped job ads.
ChatGPT generated the code, calculations and text. Verify before attribution.

REPRODUCE OFFLINE
Run in a copy of this directory. Python 3 with pandas 2.2.3.
  python analyze.py
  python design.py
The latter script generates partitions.csv (Table 5), design.csv and information.csv
(Table 6). It checks the positive association bound in equation 6 by optimization.
Block codes concatenate ISCO group digits. A slash separates the blocks.
Width contributions in design.csv are in fractions, information.csv uses percent
and percentage points. The source register in sources.csv maps the 22 references
to the relevant claims and source links. This is a targeted narrative review,
not a systematic review. Some citations were checked through abstracts or
publisher records. No new interviews or employment outcomes were collected.
This reads ilo.csv and rates.csv, asserts employment totals and feasible cell
probabilities, and regenerates groups.csv, scenarios.csv and ranking.csv.
Each margin is rounded to one decimal percent before analysis. SEX_T, SEX_F,
SEX_M are total, female and male employment in thousands. Only total is used.
E = share medium/high exposure. U = share reporting AI use. Bounds target E
without U. min_ and max_ give complete feasible endpoint distributions.
_k means thousands. L and H are shares, shift is in fractions (0.05 = 5 pp).
E_low and U_high are adverse inputs for L only. For H reverse the shifts.
The weight year changes employment composition only. No historic AI trends.
ranking.csv shows minimum symmetric perturbations to tie clerical support.
Run python audit.py with scipy and numpy after analyze.py to verify all 28 scenarios,
reconstruct pooled bounds, unrounded results and exclusion checks.
Compile paper.tex with pdflatex. For Word run pandoc paper.tex -o draft.docx
then python word.py with python-docx. Tables are typeset from the outputs.

INPUTS AND RECONSTRUCTION
1. ILOSTAT API, raw CSV snapshot, annual modeled estimates in thousands.
https://rplumber.ilo.org/data/indicator/?id=EMP_2EMP_SEX_OCU_NB_A&ref_area=UZB
SHA256 1212be74cb0743cf52009c0fba106f5a3d85343a700241cd1bcf3388825a7b05
Filter XA:2176, OCU_ISCO08_, SEX_T. The file may be revised by ILOSTAT.
Use the included snapshot to reproduce the numbers. See https://ilostat.ilo.org/

2. World Bank (2026), Making AI Work: Jobs, Firms, and Productivity.
Europe and Central Asia Economic Update (October 2026). World Bank, Washington, DC.
https://doi.org/10.1596/978-1-4648-2366-4  CC BY 3.0 IGO
https://creativecommons.org/licenses/by/3.0/igo/
Adaptation: bar heights converted to approximate percentages and combined
with external employment weights. World Bank does not endorse this analysis.
Download original PDF to source.pdf from
https://openknowledge.worldbank.org/server/api/core/bitstreams/afdd5c1d-b0a0-490f-84dc-9d1802c5dd0f/content
SHA256 367eb2bb4307b1f78d862995d9641f6298ffe0eed695adf894bb6d09fcdbba46
Optional independent extraction with PyMuPDF 1.26.6:
  python extract.py source.pdf
Inspect Figure B2.1.1 on printed p. 40 (PDF page 58). Match bars left to right.
X and height are PDF points. Scale derived from 20 to 100 percent tick spacing.
Only U is visible for groups 6,7,9. No invisible bars are imputed as zero.
The original publication is not bundled. Its explanatory text reports about
80 percent exposure for clerical workers and 48 percent use for professionals.
The calculations use the graph, not rounded prose. No survey standard errors
or individual records were available in this figure. No p-values inferred.

BEFORE SUBMISSION
Check the complete primary data documentation and whether direct tabulations
can replace the reconstructed rates. Independently reproduce calculations.
Confirm legitimate author contributions, attribution, disclosure and relevant
journal rules. Maintain a dated log of changes. No guarantee of acceptance.
Optional crosscheck with SciPy and NumPy: python verify.py solves two linear programs for the 2025 baseline.
