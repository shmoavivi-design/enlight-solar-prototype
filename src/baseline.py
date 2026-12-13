"""Step 4: expected output for every inverter at every sunny timestamp.

Baseline = median AC of the inverters at the same site that are producing (AC > 0) at that moment.
- Median, not mean: a few inverters at zero would pull a mean down and hide the loss.
- Zeros are left out of the median for the same reason.
- If fewer than MIN_PRODUCING inverters are producing, there is no baseline for that moment:
  the comparison with neighbours is not trustworthy when most of the site is down.
"""
import pandas as pd

MIN_PRODUCING = 11   # half of the 22 inverters at each site
LOW_RATIO = 0.9      # below 90% of expected counts as "low"


def add_baseline(df):
    df = df.copy()
    sunny = df["sunny"]
    producing = sunny & (df["AC_POWER"] > 0)

    keys = [df["plant"], df["DATE_TIME"]]
    site_median = df["AC_POWER"].where(producing).groupby(keys).transform("median")
    n_producing = producing.groupby(keys).transform("sum")

    df["expected_kw"] = site_median.where(sunny & (n_producing >= MIN_PRODUCING))
    df["ratio"] = df["AC_POWER"] / df["expected_kw"]

    # How many inverters are low at this moment (missing readings are not counted as low).
    low = (df["ratio"] < LOW_RATIO)
    df["n_low_at_site"] = low.groupby(keys).transform("sum")
    df["others_low"] = df["n_low_at_site"] - low.astype(int)
    return df.drop(columns="n_low_at_site")
