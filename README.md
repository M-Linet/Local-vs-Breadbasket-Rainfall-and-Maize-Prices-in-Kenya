# Local vs Breadbasket Rain: A Time Series Analysis of Kenya's Maize Prices

When rain fails, does a Kenyan market's maize price follow its **own county's rain**, or rain in the **breadbasket counties** that grow the country's surplus?

Earlier work on Kenya has either linked local rain to prices or studied how prices move between markets. This project tests both rain sources together, because a market such as Nairobi or Mombasa is a deficit market that depends on maize from elsewhere. The [literature review](LITERATURE.md) sets out what is already known and how far this question is new.

## Current finding

**These data cannot tell whether local or breadbasket rain matters more.** An earlier version of this project leaned towards breadbasket rain. That lead disappeared once earlier rain was controlled for.

| Outside the breadbasket (11 markets) | First version | Revised |
|---|---:|---:|
| Breadbasket rain | -4.8% | -2.2% |
| Local rain | 0.0% | -2.6% |
| Difference | -4.7 points (p = 0.31) | 0.4 points (p = 0.93) |

P-values here use a wild cluster bootstrap by year. The [placebo diagnosis](docs/placebo_diagnosis.md) explains what changed and why. Production weights and monthly inflation are still to be added.

## First version results

The figure and tables below are kept as a record of the first version.

![Maize price response to rainfall by market group](figures/impulse_responses.png)

**The first version favoured breadbasket rain, but did not prove it.** These are monthly data from 14 markets, mid-2006 to mid-2024.

| Outside the breadbasket (11 markets) | Price change 3–9 months after rain 1 SD above normal | Standard error | p-value |
|---|---|---:|---:|
| Breadbasket rain | **-4.8%** | 2.5 | 0.057 |
| Local rain | 0.0% | 2.6 | 0.99 |
| Difference | -4.7 points | 4.4 | 0.29 |

- Breadbasket rain has the larger coefficient in all nine specifications in `results/robustness.csv`, not counting the placebo.
- **The difference between the two rains is not statistically significant**, so this does not show that breadbasket rain matters more.
- A year-shuffling test gives p = 0.100 for the breadbasket coefficient.
- **The placebo fails.** Rain should not explain price changes from 7–13 months earlier, yet the local-versus-breadbasket gap does (p = 0.029). Price cycles may be contaminating these estimates, so treat them as associations, not causal effects.

By group, on the same 3–9 month window:

| Group | Breadbasket rain | Year-shuffling p | Caution |
|---|---|---:|---|
| Breadbasket (Eldoret, Nakuru) | -6.6% | 0.11 | Breadbasket rain only, because the two rains are almost identical here |
| Urban deficit (Nairobi, Mombasa, Kisumu) | -5.2% | 0.18 | |
| Semi-arid (Kitui, Kilifi, Kajiado) | -9.9% | 0.04 | Two of three markets cover only 2015–2020 |
| Arid and remote (6 markets) | -1.8% | 0.34 | Retail prices, while cities are wholesale |

The smaller response in arid markets is a lead worth testing, but market remoteness and price type are mixed together in this sample.

> **Data update, December 2026.** Prices and rainfall now come from the original publishers. See [data quality](docs/data_quality.md) and the [analysis plan](docs/analysis_plan.md).

## Method

- **Outcome:** log real maize price change, averaged over months 3–9, by local projection (Jordà 2005).
- **Shock:** 6-month gamma SPI on a 1991–2020 baseline. Breadbasket rain averages Trans Nzoia, Uasin Gishu, Nakuru, Narok and Bungoma, unweighted.
- **Controls:** market × calendar-month fixed effects and three lags of price change.
- **Inference:** standard errors clustered by year, plus year-shuffling randomisation tests.

The market list, market groups, shock, and 3–9 month outcome were set before the first regression, though after checking which markets had data. The pooled test and everything in `src/robustness.py` came after a first look at results, so they are exploratory. The price deflator was also replaced after that first look, because the original CPI figures did not match the published inflation series.

## Limitations

- About 15 years of independent rainfall variation, so power is low.
- Local and breadbasket rain often move together (correlation 0.4–0.97).
- Breadbasket rain is unweighted, because no county production weights are used yet.
- Uganda and Tanzania supply is not modelled.
- Most arid and semi-arid series stop in 2020.
- Annual CPI is interpolated to months. Results are similar with nominal prices.

## Reproduce

```bash
pip install -r requirements.txt
./run_all.sh
```

## Next steps

1. Read the closest Kenyan paper in full; only its abstract has been read (see [LITERATURE.md](LITERATURE.md)).
2. Replace annual inflation with monthly CPI from KNBS (see [DATA_PROVENANCE.md](DATA_PROVENANCE.md)).
3. Add more markets to improve power.
4. Add lagged rain and a wild cluster bootstrap.
5. Weight breadbasket rain by county maize production.
6. Add Uganda, Tanzania and Ethiopia rainfall.
7. Control for government maize policy and fuel prices.
8. Address the failed placebo by modelling the price cycle directly.

## Related work

- [Compound Crisis Cascade: Kenya](https://github.com/MutwiriC/compound-crisis-cascade-kenya): local rainfall, prices and conflict
- [Kenya food price forecast](https://github.com/MghongoDev/kenya-food-price-forecast): maize price forecasting
- [Satellite drought indicators](https://github.com/craigouma/eo-drought-food-security-kenya): food insecurity prediction

## Licence

The code is released under the [MIT License](LICENSE). The MIT License does not cover the files in `data/raw/`, which keep their original terms. See [DATA_PROVENANCE.md](DATA_PROVENANCE.md).
