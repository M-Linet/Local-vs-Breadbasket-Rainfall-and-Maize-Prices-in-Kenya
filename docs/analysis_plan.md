# Analysis plan

Written on 24 December 2026, before the original data were obtained and before any new regression was run.

This is not a clean preregistration. Earlier results on much of the same data are already known, including the failed placebo test. The plan limits further choices; it does not erase that.

## Main question

Outside the breadbasket, do real maize prices three to nine months after unusual rain follow breadbasket rain, local rain, or both?

## Fixed choices

| Choice | Decision | Reason |
|---|---|---|
| Outcome | Average change in log real price, months 3 to 9 | Unchanged from the first version |
| Rain measure | Six month standardised index, 1991 to 2020 baseline | Unchanged from the first version |
| Breadbasket | Trans Nzoia, Uasin Gishu, Nakuru, Narok, Bungoma | Unchanged from the first version |
| Weights | Average county maize output from KNBS, fixed over time | Larger producers should count more; fixed weights do not react to drought |
| Main test | Difference between the breadbasket and local coefficients | The question is about the comparison, not one coefficient |
| Uncertainty | Wild cluster bootstrap by year, with year shuffling as a check | All markets share the same breadbasket rain each year |
| Controls | Market by calendar month effects, three lags of price change, lagged rain | Adds the lagged rain missing from the first version |

## Price series rule

1. Each market has one main series: the one with the most months.
2. Another series may extend it only if both overlap for at least 12 months. It is rescaled by the median price ratio over the overlap.
3. With a shorter overlap, the series ends. No price change is calculated across a break.
4. Kangemi may extend Nairobi, and Kibuye may extend Kisumu, under the same rule.

## Placebo and stopping rule

The placebo asks whether rain explains price changes 7 to 13 months **before** it fell. It should not.

- **If the local and breadbasket gap has p < 0.10 in the placebo**, the study makes no claim that rain moves prices. Results are presented as descriptive patterns.
- **If it passes**, wording is still cautious, because policy, fuel and imports also matter.

## Details settled before running (24 December 2026)

The author approved the price series rule and the stopping rule. These gaps in the plan were filled before the corrected prices or the placebo diagnosis were run.

- **Extending a series** covers months missing from the main series, before, after or inside it.
- **Lagged rain** means the local and breadbasket indices 6 and 12 months earlier. The index covers six months, so these windows do not overlap.
- **The placebo decision** uses the same controls and the same wild cluster bootstrap as the main model. The ordinary clustered p-value and the year shuffling p-value are reported beside it.
- **Diagnosis checks:** persistence of rain from year to year, lagged rain as a control, reliability of the p-value with about 15 years, and the influence of single years.
- Production weights and monthly CPI are not ready, so the placebo will be run again when they are added. That later run is the one that decides.

## Final run, declared before running (26 December 2026)

All planned inputs are now ready. The code is `src/final_analysis.py`.

- **Prices:** corrected series, divided by a monthly index built from Central Bank of Kenya inflation
- **Breadbasket rain:** weighted by average county maize output, 2020 to 2024
- **Controls:** market by calendar month effects, three lags of price change, and rain 6 and 12 months earlier
- **Decision:** the wild cluster bootstrap p-value for the placebo gap in this run. Below 0.10, results are described as patterns only.
- **Also reported:** nominal prices, unweighted breadbasket rain, three and nine month rain, and leaving out each year. For nine month rain the earlier windows are 9 and 18 months, so they do not overlap.

## Reported whatever the result

- The original version and the corrected version, side by side
- Nominal prices, three and nine month rain, and unweighted breadbasket rain
- Results without each year in turn
- Every departure from this plan, with the reason

## Order of work

1. Replace the rainfall, price and inflation files with originals.
2. Rerun the first version unchanged on the new files.
3. Apply the price series rule and explore the data.
4. Diagnose the placebo.
5. Run the main analysis.
