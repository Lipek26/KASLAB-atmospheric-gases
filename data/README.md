# Where the measurements came from

I downloaded the data for the Kasprowy Wierch station in Poland (station code  **KAS** ) from the publishers’ website. The publishers credit Łukasz Chmura and Jarosław Nęcki (AGH University of Krakow) as contributors to the station data. This repository includes the original files and a smaller, human-readable table covering  **1 January 2022 to 31 March 2026** . The original files cover longer periods.

| Gas  | File in this repository                                                           | Publisher record                                                              | Release and coverage of the archived file                 |
| ---- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------- |
| CO₂ | [Original NetCDF](raw/co2_kas_surface-insitu_53_7magl.nc)                          | [ICOS Carbon Portal](https://meta.icos-cp.eu/objects/f75F9bS6fdWJ9DJH8akKn7Fh) | European ObsPack v12.1, July 1996–March 2026, 7 m intake |
| CH₄ | [Original NetCDF](raw/ch4_kas_surface-insitu_53_7magl.nc)                          | [ICOS Carbon Portal](https://meta.icos-cp.eu/objects/u-FkzOBcLtY1nVsVLd3mSpd5) | European ObsPack v12.1, July 1996–March 2026, 7 m intake |
| CO   | [Original WDCGG text file](raw/co_kas6445_surface-insitu_163_9999-9999_hourly.txt) | [WDCGG dataset DOI](https://doi.org/10.50849/WDCGG_0163-6445-3001-01-01-9999)  | Version 2026-02-19-1442, January 2022–December 2025      |

The NetCDF files are byte-for-byte copies of the ICOS data objects. The CO file is the hourly text member from the WDCGG download archive, including its metadata, code definitions and citation. To verify the archived files on a system with GNU Coreutils, run `sha256sum -c data/SHA256SUMS` from the repository root. [Expected digests](SHA256SUMS)

## From publisher records to a usable table

The [preparation script](../scripts/prepare_data.py) reads the beginning of each averaging interval, checks for duplicate timestamps and aligns the records to every UTC hour in the study window. It converts the ICOS mole fractions from mol/mol to ppm (×10⁶) or ppb (×10⁹), reads WDCGG's WMO-scale CO value in ppb and converts fill values to empty fields. The exported concentrations are rounded to five decimal places. The notebook applies the quality filters so readers can inspect the flags first. [Download the analysis CSV](kasprowy_hourly.csv)

| CSV field                            | Meaning                                                                                                                        |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `hour_utc`                         | Start of the hourly averaging interval in UTC                                                                                  |
| `co2_ppm`, `ch4_ppb`, `co_ppb` | Atmospheric dry-air mole fraction on the source calibration scale. Units are given in the column names.                        |
| `co2_flag`, `ch4_flag`           | ObsPack quality flags. The analysis requires `O`, accepted after manual quality review.                                      |
| `co2_n`, `ch4_n`                 | Number of individual measurements contributing to the hour. The analysis requires a positive count.                            |
| `co_flag`                          | WDCGG quality class. The analysis accepts classes 1 and 2.                                                                     |
| `co_provider_flag`                 | Original AGH CO flag. The first character must be a period for a valid observation. This includes both regional and local air. |

The CO source ends at 22:00 UTC on 31 December 2025. The CO₂ and CH₄ series have their last hourly interval starting at 22:00 UTC on 31 March 2026. The calendar retains the final 23:00 hours and all other gaps so that coverage can be calculated against elapsed time.

## Data sources and terms of use Data sources and terms of use

I downloaded the CO₂ and CH₄ measurements for Kasprowy Wierch from the ICOS Carbon Portal and the CO measurements from WDCGG.

- CO₂ — Chmura, Ł. and Nęcki, J. (2026). Obspack CO₂ time-series result from Kasprowy Wierch (7.0 m). European ObsPack, ICOS Carbon Portal. CO₂ record
- CH₄ — Chmura, Ł. and Nęcki, J. (2026). Obspack CH₄ time-series result from Kasprowy Wierch (7.0 m). European ObsPack, ICOS Carbon Portal. CH₄ record
- CO — Chmura, Ł. and Nęcki, J. (AGH). Atmospheric CO at Kasprowy Wierch by AGH University of Krakow. WDCGG, version 2026-02-19-1442. Retrieved 19 November 2026. CO record
  The two ICOS records are licensed under CC BY 4.0. For this analysis, I extracted a subset of the measurements and converted units as described above. CC BY 4.0 licence

WDCGG asks users to credit the contributors and the data centre and to offer the contributors co-authorship for substantial scientific use. GAW data policy
