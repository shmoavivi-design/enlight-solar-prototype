"""Section 5: test the method without labels by planting faults we know the answer to.

The original files are never changed. We load the data, copy it, lower the output of one
healthy inverter in a known window, run baseline + event detection on the copy, and compare
what was found with what was planted.
"""
import pandas as pd
from baseline import add_baseline
from events import find_events, HOURS

# (name, start, end, factor, should_be_found)
SCENARIOS = [
    ("A: 70% for 2 days",        "2020-05-25 00:00", "2020-05-26 23:45", 0.70, True),
    ("B: off for 3 hours",       "2020-06-03 11:00", "2020-06-03 13:45", 0.00, True),
    ("C: 90% for a week",        "2020-05-28 00:00", "2020-06-03 23:45", 0.90, True),
    ("D: 80% for 1 hour",        "2020-06-05 12:00", "2020-06-05 12:45", 0.80, False),
    ("E: 97% for the whole month", "2020-05-15 00:00", "2020-06-17 23:45", 0.97, False),
]


def pick_healthy_inverter(df, plant=1):
    """The plant-1 inverter closest to the site median, with no events of its own."""
    base = add_baseline(df)
    events = find_events(base)
    flagged = set(events.loc[events["plant"] == plant, "inverter"])
    s = base[(base["plant"] == plant) & base["ratio"].notna()]
    closeness = (s.groupby("INVERTER")["ratio"].median() - 1).abs().sort_values()
    return next(inv for inv in closeness.index if inv not in flagged)


def run_scenario(df, inverter, start, end, factor, plant=1):
    test = df.copy()
    window = ((test["plant"] == plant) & (test["INVERTER"] == inverter)
              & test["DATE_TIME"].between(pd.Timestamp(start), pd.Timestamp(end)))
    planted_kwh = (test.loc[window & test["sunny"], "AC_POWER"] * (1 - factor) * HOURS).sum()
    test.loc[window, "AC_POWER"] = test.loc[window, "AC_POWER"] * factor

    ev = find_events(add_baseline(test))
    ev = ev[(ev["plant"] == plant) & (ev["inverter"] == inverter)]
    return ev, planted_kwh


def run_all(df, inverter=None):
    """inverter: which inverter to plant faults in. Default: the healthiest one under the current baseline.
    Pass it explicitly to compare two baselines on the same inverter."""
    inverter = inverter or pick_healthy_inverter(df)
    rows = []
    for name, start, end, factor, expected in SCENARIOS:
        ev, planted = run_scenario(df, inverter, start, end, factor)
        found = len(ev) > 0
        rows.append(dict(
            scenario=name, inverter=inverter, should_be_found=expected, found=found,
            passed=found == expected,
            event_kinds=", ".join(sorted(set(ev["kind"]))) if found else "",
            detected_start=ev["start"].min() if found else None,
            detected_end=ev["end"].max() if found else None,
            planted_kwh=round(planted), detected_kwh=int(ev["energy_lost_kwh"].sum()) if found else 0))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    import sys
    from clean import clean_all
    result = run_all(clean_all(sys.argv[1]))
    result.to_csv(f"{sys.argv[2]}/synthetic_test.csv", index=False)
    pd.set_option("display.width", 250)
    print(result.to_string(index=False))
