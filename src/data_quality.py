"""Build row-level lists of data gaps and anomalies.

Usage: python data_quality.py <data_dir> <output_dir>
Writes data_gaps.csv and anomalies.csv.
"""
import sys
import pandas as pd
from load import load_plant, full_time_index

STEP = pd.Timedelta("15min")
SUNNY = 0.3          # kW/m2: irradiation above this counts as "strong sun"
DAY_HOURS = (6, 18)  # hours treated as daytime when describing gaps


def to_runs(times):
    """Group a sorted list of timestamps into runs of consecutive 15-minute steps.
    Returns a list of (start, end, n_samples)."""
    times = pd.Series(sorted(times))
    if times.empty:
        return []
    new_run = times.diff() != STEP          # True where a new run begins
    run_id = new_run.cumsum()
    return [(g.iloc[0], g.iloc[-1], len(g)) for _, g in times.groupby(run_id)]


def daytime_count(start, end):
    hours = pd.date_range(start, end, freq="15min").hour
    return int(((hours >= DAY_HOURS[0]) & (hours < DAY_HOURS[1])).sum())


def find_gaps(plant, gen, weather):
    rows = []
    full = set(full_time_index(gen))
    gen_times = set(gen["DATE_TIME"])
    weather_times = set(weather["DATE_TIME"])

    # 1. Whole site silent: no generation row for any inverter.
    for s, e, n in to_runs(full - gen_times):
        rows.append(dict(plant=plant, inverter="ALL", gap_type="site_no_generation",
                         start=s, end=e, samples=n, daytime_samples=daytime_count(s, e)))

    # 2. Weather sensor silent.
    for s, e, n in to_runs(full - weather_times):
        rows.append(dict(plant=plant, inverter="WEATHER", gap_type="no_weather",
                         start=s, end=e, samples=n, daytime_samples=daytime_count(s, e)))

    # 3. One inverter silent while the site is reporting.
    for inv, g in gen.groupby("INVERTER"):
        missing = gen_times - set(g["DATE_TIME"])
        for s, e, n in to_runs(missing):
            rows.append(dict(plant=plant, inverter=inv, gap_type="inverter_missing",
                             start=s, end=e, samples=n, daytime_samples=daytime_count(s, e)))
    return rows


def find_anomalies(plant, gen, weather):
    rows = []
    merged = gen.merge(weather, on="DATE_TIME", how="left")

    # 1. Generation row with no weather row: cannot tell whether the sun was up.
    no_w = merged[merged["IRRADIATION"].isna()]["DATE_TIME"].unique()
    for s, e, n in to_runs(no_w):
        rows.append(dict(plant=plant, inverter="ALL", anomaly_type="generation_without_weather",
                         start=s, end=e, samples=n, detail=""))

    # 2. Zero output in strong sun, per inverter, with how many inverters were at zero at once.
    sunny = merged[merged["IRRADIATION"] > SUNNY]
    zeros_per_time = (sunny["AC_POWER"] == 0).groupby(sunny["DATE_TIME"]).sum()
    sunny_times = set(sunny["DATE_TIME"])
    for inv, g in sunny[sunny["AC_POWER"] == 0].groupby("INVERTER"):
        for s, e, n in to_runs(g["DATE_TIME"]):
            together = zeros_per_time.loc[s:e].max()
            rows.append(dict(plant=plant, inverter=inv, anomaly_type="zero_in_sun",
                             start=s, end=e, samples=n,
                             detail=f"max inverters at zero together: {together}"))

    # 3. Production at night (irradiation exactly 0).
    night_prod = merged[(merged["IRRADIATION"] == 0) & (merged["AC_POWER"] > 0)]
    for inv, g in night_prod.groupby("INVERTER"):
        for s, e, n in to_runs(g["DATE_TIME"]):
            peak = g[(g["DATE_TIME"] >= s) & (g["DATE_TIME"] <= e)]["AC_POWER"].max()
            rows.append(dict(plant=plant, inverter=inv, anomaly_type="production_at_night",
                             start=s, end=e, samples=n, detail=f"max AC {peak:.2f} kW"))

    # 4. Irradiation reported between 20:00 and 04:00.
    h = weather["DATE_TIME"].dt.hour
    night_irr = weather[((h >= 20) | (h < 4)) & (weather["IRRADIATION"] > 0)]
    for s, e, n in to_runs(night_irr["DATE_TIME"]):
        peak = night_irr[(night_irr["DATE_TIME"] >= s) & (night_irr["DATE_TIME"] <= e)]["IRRADIATION"].max()
        rows.append(dict(plant=plant, inverter="WEATHER", anomaly_type="irradiation_at_night",
                         start=s, end=e, samples=n, detail=f"max {peak:.4f} kW/m2"))

    # 5. TOTAL_YIELD going down (a lifetime counter should only rise). One row per inverter-day.
    g = gen.sort_values(["INVERTER", "DATE_TIME"]).copy()
    g["drop"] = g.groupby("INVERTER")["TOTAL_YIELD"].diff()
    drops = g[g["drop"] < 0]
    for (inv, day), d in drops.groupby(["INVERTER", drops["DATE_TIME"].dt.date]):
        rows.append(dict(plant=plant, inverter=inv, anomaly_type="total_yield_decrease",
                         start=d["DATE_TIME"].min(), end=d["DATE_TIME"].max(), samples=len(d),
                         detail=f"largest drop {d['drop'].min():,.0f} kWh"))
    return rows


if __name__ == "__main__":
    data_dir, out_dir = sys.argv[1], sys.argv[2]
    gaps, anomalies = [], []
    for plant in (1, 2):
        gen, weather = load_plant(data_dir, plant)
        gaps += find_gaps(plant, gen, weather)
        anomalies += find_anomalies(plant, gen, weather)

    gaps = pd.DataFrame(gaps).sort_values(["plant", "start", "inverter"])
    gaps["hours"] = gaps["samples"] * 0.25
    anomalies = pd.DataFrame(anomalies).sort_values(["plant", "anomaly_type", "start", "inverter"])
    anomalies["hours"] = anomalies["samples"] * 0.25

    gaps.to_csv(f"{out_dir}/data_gaps.csv", index=False)
    anomalies.to_csv(f"{out_dir}/anomalies.csv", index=False)
    print(f"{len(gaps)} gap rows, {len(anomalies)} anomaly rows")
