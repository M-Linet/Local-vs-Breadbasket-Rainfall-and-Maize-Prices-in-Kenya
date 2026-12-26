# Data provenance

Status on 26 December 2026. The annual inflation file is kept only to reproduce the first version. The final run uses the monthly figures described below.

| | Maize prices | Rainfall | Inflation |
|---|---|---|---|
| File | `data/raw/wfp_food_prices_ken.csv` | `data/raw/ken_rainfall_subnat_full.csv.gz` | `data/raw/kenya_cpi_inflation_fred.csv` |
| Publisher | World Food Programme, on [HDX](https://data.humdata.org/dataset/wfp-food-prices-for-kenya) | World Food Programme on [HDX](https://data.humdata.org/dataset/ken-rainfall-subnational), from CHIRPS version 2, UC Santa Barbara (Funk et al., 2015) | World Bank, through [FRED](https://fred.stlouisfed.org/data/FPCPITOTLZGKEN) |
| Obtained from | Downloaded from HDX by the author | Downloaded from HDX by the author | Copied from the FRED table |
| Acquired | 24 December 2026 | 24 December 2026 | On or before 5 November 2026 |
| Licence | CC BY-IGO, stated on HDX | CC BY, stated on HDX | Terms still to be checked |
| Period in file | January 2006 to November 2026 | January 1981 to December 2026 | 2007 to 2024, annual |
| Coverage | 203 maize markets; 14 used | About 70 older districts, averaged to 47 counties | National |
| Unit of observation | Commodity, market and month | District and ten day period | Year |
| Main variables | Price, unit, commodity, price type | Rainfall in mm | Annual inflation, percent |

`data/reference/machakos_chirps_check.csv` holds March to August rainfall for Machakos, 2015 to 2025. It was extracted separately from CHIRPS through Google Earth Engine for the author's drought project. It is used only to check the county table.

| Original download | SHA-256 |
|---|---|
| Prices | `c561375ceeb4fd5a39a5ca3d9990f2eec5c5d187fbfea9d13cfee580612fcdae` |
| Rainfall, before compression | `62bcdbbda038adc9f662d4bc4cae90c65bff98fab506899debd8e01551c32f7f` |

## Matching districts to counties

Each district code begins with the code of the county that contains it. For the 18 counties checked, the district areas add up to within 3% of the county area, except Turkana (15% smaller), Nairobi (15% larger) and Mombasa (41% larger). The last two are small, so whole pixels cover them poorly.

## Inputs added for the final run

| | Monthly inflation | County maize output |
|---|---|---|
| File | `data/raw/cbk_inflation_rates.csv` | `data/raw/knbs_maize_production_tonnes.csv` |
| Publisher | [Central Bank of Kenya](https://www.centralbank.go.ke/inflation-rates/), using KNBS figures | KNBS, National Agriculture Production Report 2025, Annex 1 |
| Obtained from | Copied from the table on the CBK website | Five counties copied from a [spreadsheet by Stats Kenya](https://github.com/Joy006-stack/kenya-maize-analysis). The 2023 and 2024 values match [Business Radar](https://businessradar.co.ke/top-maize-producing-counties-in-kenya/), which cites Annex 1 |
| Acquired | 26 December 2026 | 26 December 2026 |
| Period | January 2005 to November 2026 | 2020 to 2024; 2024 is provisional |
| Checks | Each year of monthly rates is compared with the published annual average | Compared across two sources |

**One correction.** CBK lists June 2024 with its two columns swapped. Inflation that month was 4.64%, and the annual average was 6.22%. The file keeps the published values and the code corrects them.

The original KNBS report has not been opened, so the 2020 to 2022 maize figures rest on one secondary source.

## Change of price file

The first version used a copy from [machange12/bei-smart](https://github.com/machange12/bei-smart). Compared with that copy, the HDX file has 1,135 more rows and lacks 32 rows for sugar, salt and wheat flour. Sixty prices differ. None of the maize prices shared by both files for the 14 study markets changed, apart from two new months for Eldoret. Rerunning the first version on the new file gives the same published results.

## How the publishers collect the data

- **Prices:** WFP combines market monitoring from several agencies, including KNBS, the Ministry of Agriculture and NDMA. HDX gives no detailed collection method, so changes in who reported a price may be hidden.
- **Rainfall:** CHIRPS blends satellite estimates with rain gauge records. WFP averages it over older district boundaries.

## Transformations

1. Keep whole maize only, using wholesale prices for cities and breadbasket markets and retail prices elsewhere.
2. Convert 90 kg bag prices to shillings per kilogram.
3. Where a month has more than one maize series, prefer white maize.
4. Remove prices more than 60% away from the market's 13 month median.
5. Divide by a consumer price index: chained from monthly inflation in the final run, interpolated from annual inflation in the first version.
6. Add ten day rainfall to months and average districts to counties, weighted by pixel count. Preliminary and incomplete months are dropped.
7. Convert six month rainfall totals to a standardised index, using 1991 to 2020 as the baseline.

## Known problems

See [docs/data_quality.md](docs/data_quality.md).

## Why these data suit the question

Prices are recorded monthly for individual markets in surplus and deficit areas, and rainfall is available for every county over the same period. The main weakness is that long price series exist for only 14 markets, and most stop between 2020 and 2022.
