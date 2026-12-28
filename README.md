# Daily activities of 20 lower-limb prosthesis users in Marrakech: a small re-analysis

I re-analysed the data of my own Licence dissertation (2023) in Python and R. The aim was to check my published numbers, correct the errors, and show how uncertain percentages are with only 20 patients.

**This is a descriptive study. It cannot show that prostheses cause autonomy.**

## Question

Among 20 lower-limb amputees who use a prosthesis, what proportion report doing daily activities without help, and how precise are these proportions?

## Data (described, not included)

- **Source:** dissertation *"L'impact des prothèses sur l'autonomie des amputés du membre inférieur pris en charge au niveau du centre FORMA"*, ISPITS Marrakech, defended on 20 June 2023, written with a co-author.
- **Participants:** 20 people, 5 for each of 4 amputation levels (foot, trans-tibial, knee disarticulation, trans-femoral), fitted at the training centre for orthotists-prosthetists in Marrakech.
- **Collection:** questionnaire by telephone. All answers are self-reported.
- **File used here:** an English copy of the data.
- **Privacy:** the patient-level file is not published. This repository contains only code and aggregate results.

The columns are described in [docs/data_dictionary.md](docs/data_dictionary.md).

## Methods

1. **Python (pandas):** remove the row identifier, check the data, recompute the published percentages and compare them with the thesis.
2. **Python (statsmodels):** 95% Wilson confidence intervals, also written by hand as a check.
3. **R:** the same intervals with `prop.test(x, n, correct = FALSE)`, compared with Python.
4. Counts by amputation level, with no statistical test because each group has 5 patients.

Blank cells were not filled in. All of them belong to follow-up questions that did not apply (for example, "can you get up after a fall?" for people who never fell).

## Results

### 1. Does the thesis hold up?

Of 35 published percentages that I recomputed, 34 matched and 1 did not. The larger problems were in the text and in the summary scores.

| Published in the thesis | Thesis | Recomputed | Difference | Explanation |
|---|---|---|---|---|
| Mean age | 52 years | 55.8 years | +3.8 | The thesis text is wrong. Its own Figure 4 also gives 55.8. |
| Able to get up after a fall | 70% | 66.7% (8 of 12) | -3.3 points | 70% is not possible with 12 people. |
| "Autonomy in domestic activities" | 85.45% | 85.15% | -0.30 points | It is a mean of 11 percentages, not a share of patients. |
| Same score, without the item "has fallen" | 85.45% | 87.67% | +2.22 points | Having fallen is not a sign of autonomy, so it should not be in the score. |
| "Autonomy in outside activities" | 62.77% | 65.71% (7 yes/no items) | +2.94 points | Not reproduced: the thesis does not say which items it used. |
| "Autonomy in leisure activities" | 47.5% | 47.5% | 0 | Mean of two very different items (5% and 90%). |

Other inconsistencies inside the thesis:

- **Walking speed and quality:** the text under Figure 25 says 70% are *not* satisfied. The figure and the data show the opposite: 70% say it suits their tasks.
- **Feeling ready (Figure 9):** the thesis presents this as preparation for the prosthesis. The question was about being ready to return to social life.
- **Vehicle types:** the percentages (10, 20, 50, 20) cannot come from the 9 people who drive (50% would be 4.5 people). They fit 10 people. This variable is not in my file, so I could not check it.
- **Job types:** the figure shows 28% + 6 x 12%. This fits 8 workers if one job has 2 people (25%, not 28%) and six jobs have 1 (12.5%). This variable is not in my file either.

Full tables: [items](results/thesis_comparison_items.csv), [summary](results/thesis_comparison_summary.csv).

### 2. How precise are the percentages?

![Proportions with 95% Wilson intervals](results/fig1_wilson_intervals.png)

| Activity | Count | Percent | 95% Wilson interval |
|---|---|---|---|
| Dresses alone | 20 of 20 | 100% | 84% to 100% |
| Uses stairs alone | 18 of 20 | 90% | 70% to 97% |
| Walks outside without help | 15 of 20 | 75% | 53% to 89% |
| Has fallen with the prosthesis | 12 of 20 | 60% | 39% to 78% |
| Gets up alone after a fall (fallers only) | 8 of 12 | 67% | 39% to 86% |
| Working | 8 of 20 | 40% | 22% to 61% |

Even "100%" (20 of 20) is compatible with a true value as low as 84%.

Python and R gave the same 21 intervals to 4 decimal places ([comparison table](results/wilson_python_vs_r.csv), [R figure](results/fig3_wilson_intervals_R.png)).

### 3. By amputation level

![Counts by amputation level](results/fig2_by_amputation_level.png)

> **Warning:** each group has only 5 patients, so one person changes a result by 20 percentage points. These counts describe these 20 people. They do not show that one amputation level does better than another.

## What this data cannot tell us

- **Not the effect of prostheses.** There is no comparison group and no measurement before the prosthesis. The thesis used words such as "impact" and "thanks to the prosthesis"; the data do not support them.
- **Nothing about people without a prosthesis.** Patients who did not wear their prosthesis were excluded. They may be the ones with the most difficulties, so the results may look too positive.
- **Not all amputees.** There are 20 patients from one centre. Each level has 5 patients by design, so the total does not reflect how common each level really is.
- **Who refused is unknown.** The thesis reports a 100% response rate but also says that some patients refused. The number of refusals is not given.
- **Only what people said by telephone.** Answers were not checked by an examination. People may forget falls or prefer to say that they manage alone.
- **Uncertainty is larger than the intervals show.** The Wilson interval only covers random variation in a simple random sample. It does not cover selection or self-report problems.
- **The questions were not a validated scale.** Averaging them gives a number that is hard to interpret.

**A better study would need:** a larger sample with a calculated size; several centres; people who stopped using or never received a prosthesis; measurements before fitting and during follow-up; a validated scale and a walking test; the cause of amputation, other diseases and time since amputation; and a record of who refused.

## How to run it

The patient data are not included, so scripts 01, 02, 03 and 05 need the private file. The other four scripts (04, 06 and both R scripts) use only the aggregate tables in `results/`, so anyone can run them.

```
pip install -r requirements.txt

python python/01_inspect.py
python python/02_clean.py
python python/03_compare_with_thesis.py
python python/04_confidence_intervals.py
python python/05_by_level.py
python python/06_charts.py

Rscript r/01_wilson_intervals.R
Rscript r/02_figure.R
```

Run the commands from the main folder. The data file must be at `data/private/pfedata.xlsx`; git ignores that folder. R needs the package `ggplot2`.
