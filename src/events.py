"""Steps 5-6: find underperformance events and the energy each one lost.

Two kinds of event:
- 'drop'  (type A): ratio below DROP_RATIO for at least DROP_MIN_SAMPLES consecutive sunny samples.
                    Short gaps in the data (up to MAX_GAP_SAMPLES) do not break an event,
                    and they are not counted as loss.
- 'chronic' (type B): daily ratio below DAY_RATIO for at least MIN_DAYS consecutive days.
                    Samples already inside a 'drop' event are left out, so nothing is counted twice.
Thresholds were chosen on plant 1 so that healthy inverters raise no false alarms (see README).

Energy: each sample is 15 minutes, so energy (kWh) = power (kW) x 0.25.
"""
import pandas as pd

HOURS = 0.25
DROP_RATIO, DROP_MIN_SAMPLES, MAX_GAP_SAMPLES = 0.85, 8, 4
DAY_RATIO, MIN_DAYS, MIN_SAMPLES_PER_DAY = 0.95, 3, 20


def find_drops(df):
    """Return drop events, and the set of row indexes that belong to them."""
    events, used = [], set()
    rows = df[df["expected_kw"].notna()].sort_values(["plant", "INVERTER", "DATE_TIME"])
    for (plant, inv), g in rows.groupby(["plant", "INVERTER"]):
        current, gap = [], 0
        prev_time = None
        for idx, r in g.iterrows():
            # A jump in time (night, or no baseline) closes any open event.
            if prev_time is not None and r["DATE_TIME"] - prev_time > pd.Timedelta("15min"):
                _close(current, events, used, df, plant, inv)
                current, gap = [], 0
            prev_time = r["DATE_TIME"]
            if pd.isna(r["AC_POWER"]):          # missing reading: tolerated, not counted
                gap += 1
                if gap > MAX_GAP_SAMPLES:
                    _close(current, events, used, df, plant, inv)
                    current, gap = [], 0
            elif r["ratio"] < DROP_RATIO:
                current.append(idx)
                gap = 0
            else:
                _close(current, events, used, df, plant, inv)
                current, gap = [], 0
        _close(current, events, used, df, plant, inv)
    return events, used


def _close(current, events, used, df, plant, inv):
    if len(current) >= DROP_MIN_SAMPLES:
        events.append(_describe(df.loc[current], df, plant, inv, "drop"))
        used.update(current)


def find_chronic(df, used):
    events = []
    rows = df[df["expected_kw"].notna() & df["AC_POWER"].notna()]
    rows = rows.assign(day=rows["DATE_TIME"].dt.normalize())
    daily = rows.groupby(["plant", "INVERTER", "day"]).agg(
        actual=("AC_POWER", "sum"), expected=("expected_kw", "sum"), n=("AC_POWER", "size"))
    daily = daily[daily["n"] >= MIN_SAMPLES_PER_DAY]
    daily["low"] = daily["actual"] / daily["expected"] < DAY_RATIO

    for (plant, inv), d in daily.reset_index().groupby(["plant", "INVERTER"]):
        d = d.sort_values("day")
        new_run = (d["day"].diff() != pd.Timedelta("1D")) | (d["low"] != d["low"].shift())
        for _, run in d[d["low"]].groupby(new_run.cumsum()[d["low"]]):
            if len(run) >= MIN_DAYS:
                in_run = rows[(rows["plant"] == plant) & (rows["INVERTER"] == inv)
                              & rows["day"].isin(run["day"])]
                in_run = in_run[~in_run.index.isin(used)]
                events.append(_describe(in_run, df, plant, inv, "chronic"))
    return events


def _describe(samples, df, plant, inv, kind):
    """One event row. Loss = expected minus actual, over samples that have a reading."""
    valid = samples[samples["AC_POWER"].notna()]
    start, end = samples["DATE_TIME"].min(), samples["DATE_TIME"].max()
    expected = valid["expected_kw"].sum() * HOURS
    actual = valid["AC_POWER"].sum() * HOURS
    window = df[(df["plant"] == plant) & (df["INVERTER"] == inv) & df["DATE_TIME"].between(start, end)
                & df["expected_kw"].notna()]
    return dict(kind=kind, plant=plant, inverter=inv, start=start, end=end,
                expected_kwh=round(expected), actual_kwh=round(actual),
                energy_lost_kwh=round(expected - actual),
                deficit_pct=round(100 * (1 - actual / expected), 1) if expected else None,
                others_low=int(valid["others_low"].median()),
                missing_samples=int(window["AC_POWER"].isna().sum()))


SITE_OTHERS_LOW = 4  # at least this many other inverters low at the same time -> a site event

# Severity by energy lost. A full inverter makes ~1,000 kWh per midday hour and ~5,500 kWh per day.
#   low    : up to 2,000 kWh      (~ less than two hours of a full inverter)
#   medium : 2,000 - 5,500 kWh    (~ up to one full day of an inverter)
#   high   : above 5,500 kWh      (~ more than a full day of an inverter)
SEVERITY_BINS = [-float("inf"), 2000, 5500, float("inf")]
SEVERITY_LABELS = ["low", "medium", "high"]


def find_events(df):
    drops, used = find_drops(df)
    chronic = find_chronic(df, used)
    ev = pd.DataFrame(drops + chronic)
    # Site event: many inverters low together points to the site (grid, heat, data), not one inverter.
    ev["scope"] = (ev["others_low"] >= SITE_OTHERS_LOW).map({True: "site", False: "inverter"})
    ev["severity"] = pd.cut(ev["energy_lost_kwh"], SEVERITY_BINS, labels=SEVERITY_LABELS)
    ev = ev.sort_values(["scope", "energy_lost_kwh"], ascending=[True, False])
    ev.insert(0, "event_id", [f"E{i:03d}" for i in range(1, len(ev) + 1)])
    return ev.reset_index(drop=True)


def loss_by_inverter(ev):
    t = ev.pivot_table(index=["plant", "inverter"], columns="scope", values="energy_lost_kwh",
                       aggfunc="sum", fill_value=0)
    t = t.reindex(columns=["inverter", "site"], fill_value=0)
    t.columns = ["lost_kwh_inverter_events", "lost_kwh_site_events"]
    t = t.reset_index()
    t["lost_kwh_total"] = t["lost_kwh_inverter_events"] + t["lost_kwh_site_events"]
    return t.sort_values("lost_kwh_inverter_events", ascending=False)
