"""Step 3: one clean table that every later step works from.

Decisions applied here (see README):
- AC_POWER only (DC is 10x off in plant 1; the yield counters are unreliable sample by sample).
- One row per inverter per 15 minutes. A missing reading stays NaN - it is never turned into 0.
- 'sunny' marks samples with irradiation above SUNNY. Rows with no weather reading are not sunny,
  because we cannot tell whether the sun was up (one timestamp in plant 1).
"""
import pandas as pd
from load import load_plant, merge_weather, full_time_index

SUNNY = 0.3  # kW/m2


def clean_plant(data_dir, plant):
    gen, weather = load_plant(data_dir, plant)
    merged = merge_weather(gen, weather, plant)

    # Full grid: every timestamp x every inverter, so gaps become explicit NaN rows.
    grid = pd.MultiIndex.from_product(
        [full_time_index(gen), sorted(gen["INVERTER"].unique())],
        names=["DATE_TIME", "INVERTER"])
    ac = merged.set_index(["DATE_TIME", "INVERTER"])["AC_POWER"].reindex(grid)

    irr = weather.set_index("DATE_TIME")["IRRADIATION"]
    df = ac.reset_index()
    df["IRRADIATION"] = df["DATE_TIME"].map(irr)
    df["plant"] = plant
    df["missing"] = df["AC_POWER"].isna()
    df["sunny"] = df["IRRADIATION"] > SUNNY
    return df[["plant", "DATE_TIME", "INVERTER", "AC_POWER", "IRRADIATION", "missing", "sunny"]]


def clean_all(data_dir):
    return pd.concat([clean_plant(data_dir, p) for p in (1, 2)], ignore_index=True)
