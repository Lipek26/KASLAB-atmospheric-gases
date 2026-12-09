# Three gases above the Tatra Mountains

**Analysis by Piotr Lipiński · November 2026**
Python · pandas · Matplotlib · Seaborn

I analysed hourly measurements of carbon dioxide (CO₂), methane (CH₄) and carbon monoxide (CO) at the KASLAB station on Kasprowy Wierch in the Polish Tatra Mountains. I compared quarterly mean concentrations across all 16 quarters from 2022 to 2025. For CO₂ and CH₄, I also compared Q1 2026 with Q1 2025. To check how gaps in the data affected the estimated change, I repeated the comparison using only readings matched by month, day and UTC hour.

> **Why sampling matters.** Using every available reading, methane averaged 10.70 ppb higher in Q1 2026 than a year earlier. Comparing the same 1,803 calendar hours in both winters reduced the difference to 9.57 ppb. The choice of comparison changes the estimated size of the rise.

**[Read in English](kasprowy_analysis_en.ipynb)** · **[Czytaj po polsku](kasprowy_analysis.ipynb)** · [Explore the hourly CSV](data/kasprowy_hourly.csv) · [See the original sources](data/README.md)

## 1. Scope and purpose

| Comparison                                 | Period                                             | Gases                                                      |
| ------------------------------------------ | -------------------------------------------------- | ---------------------------------------------------------- |
| Annual means                               | Four complete years, 2022–2025                    | CO₂, CH₄, CO                                             |
| Quarterly means and coverage               | All quarters from Q1 2022 to Q4 2025, plus Q1 2026 | CO₂ and CH₄ for 17 quarters. CO for 16, through Q4 2025. |
| Seasonal patterns and hourly correlations  | January–December 2025                             | CO₂, CH₄, CO                                             |
| Year-on-year differences at matching hours | Q1 2025 and Q1 2026                                | CO₂, CH₄                                                 |

## 2. Data preparation

I analysed publicly available measurements from the KASLAB station on Kasprowy Wierch. The datasets credit Łukasz Chmura and Jarosław Nęcki of AGH University of Krakow. The [original files](data/raw/) include two NetCDF files for CO₂ and CH₄ from European ObsPack v12.1, available through the ICOS Carbon Portal, and an hourly CO text file from the World Data Centre for Greenhouse Gases (WDCGG). See the [data notes](data/README.md) for publisher links, dataset versions, checksums and terms of use.

The [preparation script](scripts/prepare_data.py) converts the units and aligns the three sources to **37,224 UTC hours** from 1 January 2022 through 31 March 2026. The analysis uses pandas to check the time index and apply the providers' quality flags. Missing values are kept throughout. Annual and quarterly tables show the percentage of calendar hours with an accepted reading for each gas.

## 3. Exploratory analysis

Annual mean CO₂ rose from **417.73 ppm in 2022 to 426.02 ppm in 2025**. Methane rose from 1,999.00 to 2,020.40 ppb. CO followed a different pattern, peaking at 129.69 ppb in 2024 before falling to 122.84 ppb in 2025. In each of the four complete years, CO₂ had its highest quarterly mean in Q1 and its lowest in Q3. In 2025 those means were 431.70 and 417.62 ppm. CO had its lowest quarterly mean in Q4 in three of the four years. Coverage varied, falling to about 68–69% for all three gases in Q3 2023. Across the five first quarters, mean CO₂ rose from 422.64 ppm in 2022 to 435.61 ppm in 2026.

![Monthly means for CO₂, CH₄ and CO at Kasprowy Wierch in 2025. Each panel shows a different gas in its native units.](figures/monthly-means-2025.png)

CO₂ reached its lowest monthly mean in August 2025, while CO reached its lowest in December. Across the **7,973 hours** with accepted readings for all three gases, methane and CO had the strongest Pearson correlation (*r* = 0.67). Subtracting each gas's monthly mean from its hourly readings increased that correlation to 0.78.

## 4. Results from matching the hours

Each of the two most recent first quarters contained 2,160 calendar hours. There were 1,905 accepted CO₂ readings in 2025 and 2,050 in 2026. Methane had the same counts. Requiring a reading at the same month, day and UTC hour in both years left **1,803 pairs for each gas**.

| Q1 2026 minus Q1 2025 | All available hours | Matched hours |
| --------------------- | ------------------: | ------------: |
| CO₂                  |           +3.91 ppm |     +3.75 ppm |
| CH₄                  |          +10.70 ppb |     +9.57 ppb |

## 5. Conclusions

CO₂ and methane were higher in early 2026 than a year earlier even after accounting for differences in sampling times. Comparing matched hours reduced the estimated rise for both gases. Wind direction and air-mass trajectories would help test under which conditions methane and CO varied together in 2025. The CO release ends in December 2025, so a CO comparison with 2026 awaits further observations.

### Reproduce the analysis

Both notebooks follow the same section and cell order, so you can compare the explanations side by side. They cover three distinct figures and include the monthly coverage table for the two matched quarters.

To rerun the analysis locally, use Python 3.12 and the commands below from the repository root. On Windows PowerShell, use `.\.venv\Scripts\Activate.ps1` to activate the environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter nbconvert --execute --to notebook --inplace kasprowy_analysis.ipynb kasprowy_analysis_en.ipynb
```

Alternatively, open either notebook in VS Code or Jupyter, select the environment's Python kernel and choose **Run All**. Run `python scripts/prepare_data.py` to rebuild the committed CSV from the original files. The calculations and figures can be reproduced offline once the dependencies are installed.
