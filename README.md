# Local vs Breadbasket Rain: A Time Series Analysis of Kenya's Maize Prices

When rain fails, does a Kenyan market's maize price follow its **own county's rain**, or rain in the **breadbasket counties** that grow the country's surplus?

Earlier work on Kenya has either linked local rain to prices or studied how prices move between markets. This project tests both rain sources together, because a market such as Nairobi or Mombasa is a deficit market that depends on maize from elsewhere. The [literature review](LITERATURE.md) sets out what is already known and how far this question is new.

## Finding

**These data cannot tell whether local or breadbasket rain matters more for maize prices.** An early version of this project leaned towards breadbasket rain. That lead disappeared under stricter testing.

![Estimated price response to breadbasket and local rain](figures/final_result.png)

| 11 markets outside the breadbasket | First version | Final run |
|---|---:|---:|
| Breadbasket rain | -4.8% | -1.7% |
| Local rain | 0.0% | -2.7% |
| Difference (points) | -4.7 | 1.0 |
| p-value for the difference | 0.31 | 0.81 |
| Placebo p-value | 0.07 | 0.08 |

- **Prices tend to be lower after wetter seasons, but the estimates are too uncertain to rely on.** This describes a pattern. It is not evidence that rain caused it.
- **The placebo test fails.** Rain should not be linked to price changes from before it fell. The [plan](docs/analysis_plan.md) set a limit of 0.10 before the final run, and the result was 0.08. As agreed in the plan, the study makes no causal claim.
- **What changed the answer** was controlling for rain in earlier seasons. Better rainfall data, corrected price series, monthly inflation and production weights changed little.

P-values use a wild cluster bootstrap by year, because all markets share the same breadbasket rain and there are only about 15 years of it. All variants are in `results/final.csv`, and the [placebo diagnosis](docs/placebo_diagnosis.md) gives the detail.

### What this means for monitoring food prices

Local rain and breadbasket rain should both be watched. This study gives no support for relying on one and ignoring the other.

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

## Method

The first version is described here. The final run adds rain from 6 and 12 months earlier, monthly inflation, production weights and a stricter test. See the [analysis plan](docs/analysis_plan.md).

- **Outcome:** log real maize price change, averaged over months 3–9, by local projection (Jordà 2005).
- **Shock:** 6-month gamma SPI on a 1991–2020 baseline. Breadbasket rain averages Trans Nzoia, Uasin Gishu, Nakuru, Narok and Bungoma, unweighted.
- **Controls:** market × calendar-month fixed effects and three lags of price change.
- **Inference:** standard errors clustered by year, plus year-shuffling randomisation tests.

The market list, market groups, shock, and 3–9 month outcome were set before the first regression, though after checking which markets had data. The pooled test and everything in `src/robustness.py` came after a first look at results, so they are exploratory. The price deflator was also replaced after that first look, because the original CPI figures did not match the published inflation series.

## Limitations

- About 15 years of independent rainfall variation, so power is low.
- Local and breadbasket rain often move together (correlation 0.4–0.97).
- Uganda and Tanzania supply is not modelled.
- Most arid and semi-arid series stop in 2020.
- Production weights use 2020 to 2024 output, because earlier county figures were not available.

## Reproduce

```bash
pip install -r requirements.txt
./run_all.sh
```

## Next steps

1. Read Shuaibu et al. (2016) in full; only the abstract has been read (see [LITERATURE.md](LITERATURE.md)).
2. Add rainfall from Uganda, Tanzania and Ethiopia, which also supply Kenyan markets.
3. Control for government maize policy and fuel prices.
4. Study why prices and later rain are linked, for example through longer price cycles.

## Related work

- [Compound Crisis Cascade: Kenya](https://github.com/MutwiriC/compound-crisis-cascade-kenya): local rainfall, prices and conflict
- [Kenya food price forecast](https://github.com/MghongoDev/kenya-food-price-forecast): maize price forecasting
- [Satellite drought indicators](https://github.com/craigouma/eo-drought-food-security-kenya): food insecurity prediction

## Licence

The code is released under the [MIT License](LICENSE). The MIT License does not cover the files in `data/raw/`, which keep their original terms. See [DATA_PROVENANCE.md](DATA_PROVENANCE.md).
