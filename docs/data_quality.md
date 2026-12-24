# Data quality findings

Reproduce with `python src/check_data.py`. These checks look only at the inputs. No regression was rerun with changed data.

## 1. The county rainfall table is about half what it should be

For Machakos, March to August, the table gives 42% to 49% of the rainfall in a separate CHIRPS extraction for 2015 to 2025.

**Effect on the published result: probably small, but not proven.** The two series rise and fall together (correlation 0.997), and the rainfall index measures unusual seasons, not total rain. This was checked for one county only.

**Action:** replace the table. `test_rainfall_magnitude` is marked as an expected failure and will force an update once the data are fixed.

## 2. Some price changes come from switching series, not from the market

The code takes white maize where it exists and other maize where it does not. This creates 22 switches across 8 markets. The price jumps 80% in Kisumu in February 2020, 49% in Marsabit and 43% in Garissa in December 2023. Some of this may be real, or may span missing months, but the current method cannot tell.

**Action:** follow the rule in the [analysis plan](analysis_plan.md).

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
