# Data provenance

Status on 24 December 2026. **The rainfall and price files are third party copies and must be replaced with files downloaded from the original publishers before final results are reported.**

| | Maize prices | Rainfall | Inflation |
|---|---|---|---|
| File | `data/raw/wfp_food_prices_ken.csv` | `data/raw/chirps_monthly_county.csv` | `data/raw/kenya_cpi_inflation_fred.csv` |
| Publisher | World Food Programme, on [HDX](https://data.humdata.org/dataset/wfp-food-prices-for-kenya) | CHIRPS, Climate Hazards Center, UC Santa Barbara (Funk et al., 2015) | World Bank, through [FRED](https://fred.stlouisfed.org/data/FPCPITOTLZGKEN) |
| Obtained from | Copy in [machange12/bei-smart](https://github.com/machange12/bei-smart) | County table in [craigouma/eo-drought-food-security-kenya](https://github.com/craigouma/eo-drought-food-security-kenya) | Copied from the FRED table |
| Acquired | On or before 5 November 2026 | On or before 5 November 2026 | On or before 5 November 2026 |
| Licence | CC BY-IGO, stated on HDX | CHIRPS is public domain. The copied table states no licence | Terms still to be checked |
| Period in file | January 2006 to September 2026 | January 1981 to August 2026 | 2007 to 2024, annual |
| Coverage | 203 maize markets; 14 used | 47 counties | National |
| Unit of observation | Commodity, market and month | County and month | Year |
| Main variables | Price, unit, commodity, price type | Rainfall in mm | Annual inflation, percent |

`data/reference/machakos_chirps_check.csv` holds March to August rainfall for Machakos, 2015 to 2025. It was extracted separately from CHIRPS through Google Earth Engine for the author's drought project. It is used only to check the county table.

## How the publishers collect the data

- **Prices:** WFP combines market monitoring from several agencies, including KNBS, the Ministry of Agriculture and NDMA. HDX gives no detailed collection method, so changes in who reported a price may be hidden.
- **Rainfall:** CHIRPS blends satellite estimates with rain gauge records. How the copied county table was averaged is not documented.

## Transformations

1. Keep whole maize only, using wholesale prices for cities and breadbasket markets and retail prices elsewhere.
2. Convert 90 kg bag prices to shillings per kilogram.
3. Where a month has more than one maize series, prefer white maize.
4. Remove prices more than 60% away from the market's 13 month median.
5. Divide by a consumer price index interpolated from annual inflation.
6. Convert six month rainfall totals to a standardised index, using 1991 to 2020 as the baseline.

## Known problems

See [docs/data_quality.md](docs/data_quality.md).

## Why these data suit the question

Prices are recorded monthly for individual markets in surplus and deficit areas, and rainfall is available for every county over the same period. The main weakness is that long price series exist for only 14 markets, and most stop between 2020 and 2022.
