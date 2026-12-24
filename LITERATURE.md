# Literature review

**Question:** does a Kenyan market's maize price respond more to its own county's rain, or to rain in the surplus-producing counties?

**Short answer:** the idea is not new, but a Kenya-specific version may still be open. Studies elsewhere already measure weather where crops are grown rather than where they are sold. I did not find a Kenyan study that puts local and surplus-area rain in the same price model. That is not proof none exists, and one closely related Kenyan paper (section 5) has been read only in abstract.

## How this review was done

This is a focused review from web searches, not a systematic one. Sources were read with an automated summarising tool, so check any figure against the original before citing it. The table at the end shows how much of each source was available.

## 1. Weather and food prices

Many studies link weather to food prices, but they measure weather in different places.

- **Local weather.** [Hill and Fuje (2020)](https://openknowledge.worldbank.org/bitstreams/284bb506-03c9-5ae4-b22e-72db90036fb5/download) use rainfall loss in the district around each Ethiopian market. A 1-in-5-year drought raised prices about 9% early in the year, and effects were smaller after 2004 and in places with more road investment. They did not test weather in other zones. [Aker (2010)](https://fletcher.tufts.edu/research/research-publications/rainfall-shocks-markets-food-crises-effect-drought-grain-markets) goes further for Niger by comparing market pairs where drought hit one or both markets.
- **Cropland weather.** [Brown and Kshirsagar (2015)](https://gala.gre.ac.uk/id/eprint/28384/7/28384%20BROWN_Weather_and_International_Price_Shocks_%28OA%29_2015.pdf) use vegetation data over cropland across 51 countries, and weather explained prices in about 19% of commodity-market pairs. In Eldoret, a 10% greener-than-normal anomaly went with a price drop of about 9%.
- **Weather where a market's supply is grown.** This is the closest idea to this project. [Baylis and Lallemant (2019)](https://ageconsearch.umn.edu/record/339309/files/Session%201%20Paper%201%20-%20Baylis%20Lallemant.pdf) define a "market shed", the maize area supplying each market, for 874 markets in 52 countries. Only conference slides were available, and their conclusions on trade are mixed. [Alfano and Cornelissen (2022)](https://docs.iza.org/dp15761.pdf) control for rain in the area supplying each Somali market. [Anderson et al. (2023)](https://meetingorganizer.copernicus.org/EGU23/EGU23-11432.html) use climate at both a market and its "anchor market" to forecast prices in southern Africa.

The closest evidence on the theory comes from colonial India. [Donaldson (2010)](https://eprints.lse.ac.uk/38368/1/ARCWP41-Donaldson.pdf) reports that railroads cut the response of local prices to local rain almost to zero, while rain in rail-linked neighbouring districts had a weak but significant effect. If Kenyan markets are well connected, local rain should matter little and distant rain should matter more.

## 2. How prices travel between Kenyan markets

Kenyan market studies show the links this project relies on, but they do not include rainfall.

- [Gitau and Meyer (2018)](https://www.researchgate.net/publication/331952732_Spatial_price_transmission_under_different_policy_regimes_A_case_of_maize_markets_in_Kenya) study two surplus and seven deficit markets from 2000 to 2016. A 1% rise in surplus-market prices passed at least 0.72% to deficit markets in the long run. Transmission weakened under interventionist policy regimes.
- [Musyimia and Bauer (2016)](https://www.tropentag.de/2016/abstracts/full/1046.pdf) find that eight East African markets are linked, but shocks take 2 to 11 months to correct halfway. That is broadly in line with this project's 3–7 month response.
- [Gitau and Meyer's *Agrekon* paper (2018)](https://ideas.repec.org/a/ags/agreko/347849.html) finds that nearby markets are more integrated and that surplus-deficit price gaps were not fully corrected.

## 3. Policy and cross-border trade

- [Jayne, Myers and Nyoro (2006)](https://ageconsearch.umn.edu/record/25555/files/cp060346.pdf) show that the National Cereals and Produce Board moved Kitale and Nairobi prices, by about 20% on average in 1995–2004. This project does not yet control for those policies.
- [Ihle, von Cramon-Taubadel and Zorya (2010)](https://ageconsearch.umn.edu/record/96184) find no significant Uganda-Kenya border effect on price transmission, a strongly negative Tanzania-Kenya effect, and unusually strong transmission involving Nairobi. Their abstract does not mention rainfall. Ugandan rain may therefore matter for Kenyan prices, and this project leaves it out.
- [FEWS NET (2022)](https://fews.net/sites/default/files/documents/reports/EA_RSMO_2022.pdf) expected northern Kenya to receive supplies from Ethiopia's harvest. That could help explain why arid markets respond weakly to Kenyan breadbasket rain.
- [Dillon and Barrett (2016)](https://ideas.repec.org/a/oup/ajagec/v98y2016i1p154-171..html) find that oil prices reach East African maize prices mainly through transport costs, which adds a shock this project omits. Their findings on inland markets are described as suggestive.

## 4. Methods

- **Few clusters.** Standard clustered tests can reject too often with about 5–30 clusters ([Cameron, Gelbach and Miller, 2008](https://www.nber.org/papers/t0344)). This project has 15 years, so a wild cluster bootstrap should sit alongside the year-shuffling test.
- **Local projections.** The method comes from [Jordà (2005)](https://econpapers.repec.org/RePEc:aea:aecrev:v:95:y:2005:i:1:p:161-182). [Montiel Olea and Plagborg-Møller (2021)](https://arxiv.org/pdf/2007.13888) show the benefit of controlling for lags of all variables. This project includes lagged price changes but not lagged rain, which should be fixed.
- **Seasonality.** [Burke, Bergquist and Miguel (2019)](https://www.nber.org/papers/w24476) document large seasonal grain price swings in Kenya, and credit-driven storage changed them. Seasonal price cycles are one possible reason the placebo failed.

## 5. Kenyan work closest to this project

- **Must read in full:** [Shuaibu, Ogbodo, Wasige and Mashi (2016)](https://kobra.uni-kassel.de/handle/123456789/2016061350401) relate satellite vegetation to maize prices in five Kenyan markets. Only the abstract has been read. It reports a moderately strong link (0.67) between residual maize prices and global prices. Whether vegetation was measured around markets or in producing areas still has to be checked.
- [Karanja, Jayne and Strasberg](https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/technical_reports/tr29%20maize%20productivity%20and%20impact%20of%20market%20liberalization%20in%20kenya.pdf) (Tegemeo Institute) model quarterly wholesale prices in eight Kenyan markets from 1985 to 1998. Each market has one rainfall series, from the nearest weather station, lagged two quarters. Rainfall was significantly negative in Nakuru and Nyeri, positive in Kisii, and not significant in the other five. Local and producing area rain were not compared.
- [Rainfall and retail maize prices in Kenyan markets](https://github.com/lewmas9152/beem136-rainfall-maize) is a student project using WFP prices and CHIRPS rainfall at each market for 2006 to 2026. It does not test rain in producing areas.
- [Compound Crisis Cascade: Kenya](https://github.com/MutwiriC/compound-crisis-cascade-kenya) finds a 2–3 month lag from county rainfall deficits to maize price spikes in high-vulnerability counties, and no signal in Nairobi or Kiambu. Testing only local rain could explain that urban result, which is the question this project asks.
- [Kenya food price forecast](https://github.com/MghongoDev/kenya-food-price-forecast) uses rainfall around each market and finds only a modest forecasting gain.
- [Kirui (2014)](https://repository.kippra.or.ke/server/api/core/bitstreams/deb7566a-485c-423e-b347-7721ff93b071/content) uses national data and finds a five-month lag from rain to maize supply. Supply is the outcome there, not market prices.

## The gap

**Already established:** weather affects food prices, markets are linked, and studies elsewhere measure weather in supply areas.

**Apparently open, pending section 5:** a direct test in Kenya of local against surplus-area rain, in the same model, across surplus, urban deficit, semi-arid and arid markets, using market price data.

**What this project can claim today:** a first test of that question, with suggestive but inconclusive results. It should not claim to be the first, or to show a causal effect.

## What this changes in the project

1. Read Shuaibu et al. (2016) in full before making any novelty claim.
2. Add lagged rain to the local projections.
3. Add a wild cluster bootstrap.
4. Add Uganda rainfall, and consider Ethiopian rainfall for northern markets.
5. Control for National Cereals and Produce Board interventions and fuel prices.
6. Replace the unweighted breadbasket with production-weighted rain, or a market-shed measure.

## Source access

| Source | Available text |
|---|---|
| Aker (2010) | 2008 working paper, about 93% of text read; published citation from the Fletcher School listing |
| Alfano and Cornelissen (2022) | Working paper, about 83% of text read |
| Anderson et al. (2023) | Conference abstract |
| Baylis and Lallemant (2019) | Conference slides |
| Brown and Kshirsagar (2015) | Full paper |
| Burke, Bergquist and Miguel (2019) | Abstract and citation |
| Cameron, Gelbach and Miller (2008) | Abstract and citation |
| Dillon and Barrett (2016) | Abstract |
| Donaldson (2010) | March 2010 working paper, about 83% of text read |
| FEWS NET (2022) | Full report |
| Gitau and Meyer (2018), conference paper | About 95% of text read |
| Gitau and Meyer (2018), *Agrekon* | Abstract |
| Hill and Fuje (2020) | Full working paper |
| Ihle et al. (2010) | Abstract and citation record |
| Jayne, Myers and Nyoro (2006) | Full conference paper |
| Jordà (2005) | Citation only |
| Kirui (2014) | Full discussion paper |
| Montiel Olea and Plagborg-Møller (2021) | Full paper; citation from the publisher |
| Musyimia and Bauer (2016) | Extended abstract |
| Karanja, Jayne and Strasberg | Price model section |
| Shuaibu et al. (2016) | Abstract only |

## References

- Aker, J. C. (2010). Rainfall shocks, markets and food crises: The effect of drought on grain markets in Niger. *Revue d'Économie du Développement*, 24(1), 71–108.
- Alfano, M., & Cornelissen, T. (2022). *Spatial spillovers of conflict in Somalia*. IZA Discussion Paper 15761.
- Anderson, P., Davenport, F., Baylis, K., & Shukla, S. (2023). *Using domestic weather disturbances and price transmission for maize price predictions in Southern Africa*. EGU General Assembly, EGU23-11432.
- Baylis, K., & Lallemant, T. (2019). *Maize prices, trade, and climate shocks: Do trade policies mitigate the effects of climate shocks on maize prices?* IATRC Annual Meeting.
- Brown, M. E., & Kshirsagar, V. (2015). Weather and international price shocks on food prices in the developing world. *Global Environmental Change*, 35, 31–40. https://doi.org/10.1016/j.gloenvcha.2015.08.003
- Burke, M., Bergquist, L. F., & Miguel, E. (2019). Sell low and buy high: Arbitrage and local price effects in Kenyan markets. *Quarterly Journal of Economics*, 134(2), 785–842. https://doi.org/10.1093/qje/qjy034
- Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. *Review of Economics and Statistics*, 90(3), 414–427. https://doi.org/10.1162/rest.90.3.414
- Dillon, B. M., & Barrett, C. B. (2016). Global oil prices and local food prices: Evidence from East Africa. *American Journal of Agricultural Economics*, 98(1), 154–171.
- Donaldson, D. (2010). *Railroads of the Raj: Estimating the impact of transportation infrastructure*. Asia Research Centre Working Paper 41, LSE.
- FEWS NET (2022). *East Africa maize regional supply and market outlook*. November 30, 2022.
- Funk, C., et al. (2015). The climate hazards infrared precipitation with stations: A new environmental record for monitoring extremes. *Scientific Data*, 2, 150066. https://doi.org/10.1038/sdata.2015.66
- Gitau, R., & Meyer, F. (2018). Spatial market integration in the era of high food prices: A case of surplus and deficit maize markets in Kenya. *Agrekon*, 57(3–4).
- Gitau, R., & Meyer, F. (2018). *Spatial price transmission under different policy regimes: A case of maize markets in Kenya*. AEASA Annual Conference.
- Hill, R., & Fuje, H. (2020). *What is the impact of weather shocks on prices? Evidence from Ethiopia*. World Bank Policy Research Working Paper 9389.
- Ihle, R., von Cramon-Taubadel, S., & Zorya, S. (2010). *Country and border effects in the transmission of maize prices in Eastern Africa: Evidence from a semi-parametric regression model*. AAAE/AEASA Conference.
- Jayne, T. S., Myers, R. J., & Nyoro, J. (2006). *The effects of government maize marketing policies on maize market prices in Kenya*. IAAE Conference.
- Jordà, Ò. (2005). Estimation and inference of impulse responses by local projections. *American Economic Review*, 95(1), 161–182. https://doi.org/10.1257/0002828053828518
- Kirui, L. K. (2014). *Maize supply response to climate variability and prices in Kenya*. KIPPRA Discussion Paper 174.
- Montiel Olea, J. L., & Plagborg-Møller, M. (2021). Local projection inference is simpler and more robust than you think. *Econometrica*, 89(4), 1789–1823. https://doi.org/10.3982/ECTA18756
- Musyimia, S. L., & Bauer, S. (2016). *Regional market integration and price transmission in supply and consumer markets*. Tropentag 2016.
