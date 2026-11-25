"""Rebuild the analysis CSV from the three archived station files."""
from pathlib import Path

import pandas as pd
from netCDF4 import Dataset

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = DATA / "raw"
HOURS = pd.date_range(
    "2022-01-01", "2026-04-01", inclusive="left", freq="h", tz="UTC", name="hour_utc"
)


def read_obspack(gas, unit, factor):
    path = RAW / f"{gas}_kas_surface-insitu_53_7magl.nc"
    with Dataset(path) as source:
        time = pd.to_datetime(source["start_time"][:], unit="s", utc=True)
        values = source["value"][:].astype("float64").filled(float("nan"))
        count = source["nvalue"][:].astype("float64").filled(float("nan"))
        flag = source["qc_flag"][:].filled(b"-").astype(str)

    rows = pd.DataFrame({
        "hour_utc": time,
        f"{gas}_{unit}": values * factor,
        f"{gas}_flag": flag,
        f"{gas}_n": pd.array(count, dtype="Int64"),
    })
    return rows.set_index("hour_utc", verify_integrity=True)


def read_wdcgg():
    path = RAW / "co_kas6445_surface-insitu_163_9999-9999_hourly.txt"
    with path.open(encoding="utf-8") as source:
        names = next(line[2:].split() for line in source if line.startswith("# site_wdcgg_id st_year"))
    clock = ["year", "month", "day", "hour", "minute", "second"]
    start = [f"st_{field}" for field in clock]
    fields = start + ["value_wmo_scale", "QCflag", "ORG_QCflag"]
    rows = pd.read_csv(
        path, sep=r"\s+", names=names, comment="#", usecols=fields,
        na_values={"value_wmo_scale": [-999.999], "QCflag": [-9]},
        dtype={"QCflag": "Int64"},
    )
    rows["hour_utc"] = pd.to_datetime(rows[start].set_axis(clock, axis=1), utc=True)
    return (
        rows.drop(columns=start)
        .rename(columns={"value_wmo_scale": "co_ppb", "QCflag": "co_flag", "ORG_QCflag": "co_provider_flag"})
        .set_index("hour_utc", verify_integrity=True)
    )


def main():
    sources = [
        read_obspack("co2", "ppm", 1e6),
        read_obspack("ch4", "ppb", 1e9),
        read_wdcgg(),
    ]
    for source in sources:
        if not source.index.equals(source.index.floor("h")):
            raise ValueError("Expected observations on whole UTC hours")
    hourly = pd.concat([source.reindex(HOURS) for source in sources], axis=1)
    hourly.to_csv(
        DATA / "kasprowy_hourly.csv", date_format="%Y-%m-%dT%H:%M:%SZ",
        float_format="%.5f", lineterminator="\n",
    )


if __name__ == "__main__":
    main()
