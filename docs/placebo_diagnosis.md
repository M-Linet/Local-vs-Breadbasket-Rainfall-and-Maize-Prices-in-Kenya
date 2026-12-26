# Placebo diagnosis

Run on 24 December 2026, after the [analysis plan](analysis_plan.md) was fixed. Reproduce with `python src/diagnose_placebo.py`.

**The early evidence for breadbasket rain does not hold up.** Once earlier rain is controlled for, breadbasket and local rain have almost the same estimated effect, and neither is clearly different from zero.

> **Final run, 26 December 2026: the placebo fails** (p = 0.079, limit 0.10). With monthly inflation and production weights added, the main gap is 1.0 points (p = 0.81). The provisional pass described below did not hold, so the study makes no causal claim. Figures are in `results/final.csv`.

## Results

Markets outside the breadbasket. The gap is the breadbasket coefficient minus the local one, in percentage points.

| Version | Local rain | Breadbasket rain | Gap | Bootstrap p | Placebo gap | Placebo bootstrap p |
|---|---|---|---|---|---|---|
| First version | 0.0% | -4.8% | -4.7 | 0.31 | 6.3 | 0.07 |
| Corrected prices | -0.4% | -4.6% | -4.1 | 0.35 | 6.0 | 0.08 |
| First version prices, earlier rain added | -2.2% | -2.5% | -0.4 | 0.93 | 4.8 | 0.11 |
| **Corrected prices, earlier rain added** | **-2.6%** | **-2.2%** | **0.4** | **0.93** | **4.5** | **0.16** |

The last row follows the approved plan. Standard errors in that row are about 2.2 points for each rain effect and 4.1 for the gap.

## What was learned

1. **The first p-values were too confident.** With 15 years of data, the ordinary method gave the placebo p = 0.029. The bootstrap gives 0.07, and shuffling years gives 0.18.
2. **Leaving out earlier rain mattered most.** Adding rain from 6 and 12 months earlier shrinks the placebo gap and removes the main gap.
3. **The price series problem mattered little.** Correcting it moves the main gap by about half a point.
4. **No single year creates the placebo gap**, but it is about half as large without 2020 (2.4) and smaller without 2015 (3.0).

## Does the placebo pass?

Provisionally, yes: p = 0.16 is above the 0.10 limit in the plan. **This is weak reassurance.** The placebo gap is still 4.5 points, larger than the main effects, and the p-value is higher partly because the estimates are imprecise. The deciding run comes after production weights and monthly CPI are added.

## What can be said now

With 14 markets and about 15 years of data, this study cannot tell whether local or breadbasket rain matters more for maize prices. That is a limit of the data, not evidence that the two are equal.
