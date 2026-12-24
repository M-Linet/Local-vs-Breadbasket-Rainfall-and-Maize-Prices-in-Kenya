# Data quality findings

Reproduce with `python src/check_data.py`. Apart from the comparisons in sections 1 and 2, these checks look only at the inputs.

## 1. The first rainfall table was too low (fixed)

The copied county table held 27% to 59% of the rainfall in the original WFP file, depending on the county. It has been replaced.

- For Machakos, the new table is within 10% of a separate CHIRPS extraction in every year from 2015 to 2025.
- The old table was wrong in scale but not in pattern. Its monthly correlation with the original is at least 0.99 in every county checked.

**Effect on the published result: almost none.** The rainfall index measures how unusual a season is for that county, so a constant scale error mostly cancels out. The first version was rerun with only the rainfall changed.

| Outside the breadbasket | Old rainfall | Original rainfall |
|---|---|---|
| Breadbasket rain | -4.8% (p = 0.056) | -4.8% (p = 0.057) |
| Local rain | -0.1% (p = 0.96) | 0.0% (p = 0.99) |
| Difference | -4.6 points (p = 0.29) | -4.7 points (p = 0.29) |
| Placebo, difference | 6.4 points (p = 0.025) | 6.3 points (p = 0.029) |

The placebo still fails, so better rainfall data did not solve that problem.

## 2. Some price changes came from switching series (fixed)

The first version used white maize where it existed and other maize where it did not. This created 22 switches across 8 markets.

Each market now has one main series. Another series fills its missing months only if the two share at least 12 months, after rescaling by their median price ratio. Four markets use more than one series: Eldoret, Kisumu, Mombasa and Nairobi.

**Effect:** small. The main gap moves from -4.7 to -4.1 points. See the [placebo diagnosis](placebo_diagnosis.md).

## 3. More recent years add less than expected

The price file runs to November 2026, but most of the study's series stop earlier.

| Last month | Markets |
|---|---|
| December 2020 | Kitui, Lodwar, Kajiado, Kilifi, Hola, Marigat |
| November 2021 to April 2022 | Mombasa, Kisumu, Nairobi, Nakuru |
| September 2024 to November 2026 | Marsabit, Mandera, Garissa, Eldoret |

Two newer wholesale series could in principle extend the cities, but neither meets the 12 month overlap rule in the analysis plan.

| Older series | Newer series | Months in common | Agreement |
|---|---|---|---|
| Nairobi, maize | Kangemi, white dry maize | 10 | None (correlation 0.02) |
| Kisumu, maize | Kibuye, white dry maize | 1 | Cannot be judged |

**Consequence:** the city series end in 2021 or 2022. Garissa, Mandera and Marsabit end in December 2020, because their later prices are a different series with no months in common. Only Eldoret continues to 2026.

## 4. Gaps

Garissa is missing 63 months, Mandera 58 and Marsabit 50. Missing prices are left missing and are never filled in.
