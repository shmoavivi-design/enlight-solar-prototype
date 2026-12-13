"""Compare two baselines end to end: neighbours (used) vs irradiation + temperature (alternative).

Usage (from src):  python compare_baselines.py ../data ../outputs
Writes outputs/baseline_comparison.csv. Does not change any other output.

Alternative baseline: expected AC = a * irradiation + b * irradiation * module temperature,
fitted per plant (least squares) on sunny samples where the inverter produces.
The event thresholds (85%, 95%) were chosen for the neighbour baseline and are reused as they are,
so the comparison slightly favours the neighbour method.
"""
import sys
import numpy as np
import pandas as pd

from load import load_plant
from clean import clean_all
from baseline import add_baseline, LOW_RATIO
from events import find_events
import synthetic_test

WEAK_PLANT1 = {"bvBOhCH3iADSZry", "1BY6WEcLGh8j5v7"}   # the two weak inverters of plant 1


def make_physics_baseline(data_dir):
    temps = pd.concat([load_plant(data_dir, p)[1].assign(plant=p)[["plant", "DATE_TIME", "MODULE_TEMPERATURE"]]
                       for p in (1, 2)])

    def add_physics_baseline(df):
        df = df.merge(temps, on=["plant", "DATE_TIME"], how="left")
        df["expected_kw"] = np.nan
        for p in (1, 2):
            sunny = (df["plant"] == p) & df["sunny"]
            fit = sunny & (df["AC_POWER"] > 0)

            def features(mask):
                irr, temp = df.loc[mask, "IRRADIATION"], df.loc[mask, "MODULE_TEMPERATURE"]
                return np.c_[irr, irr * temp]

            coef, *_ = np.linalg.lstsq(features(fit), df.loc[fit, "AC_POWER"], rcond=None)
            df.loc[sunny, "expected_kw"] = features(sunny) @ coef
        df["ratio"] = df["AC_POWER"] / df["expected_kw"]
        keys = [df["plant"], df["DATE_TIME"]]
        low = df["ratio"] < LOW_RATIO
        df["others_low"] = low.groupby(keys).transform("sum") - low.astype(int)
        return df.drop(columns="MODULE_TEMPERATURE")

    return add_physics_baseline


def evaluate(name, baseline_fn, clean, test_inverter):
    df = baseline_fn(clean)
    ev = find_events(df)
    p1, p2 = ev[ev["plant"] == 1], ev[ev["plant"] == 2]
    synthetic_test.add_baseline = baseline_fn            # run the planted-fault test with this baseline,
    synth = synthetic_test.run_all(clean, test_inverter)  # on the same inverter for both methods
    planted_a = synth.iloc[0]
    noise = {}
    for p in (1, 2):
        r = df.loc[(df["plant"] == p) & (df["AC_POWER"] > 0), "ratio"].dropna()
        noise[p] = f"{r.quantile(.05):.2f}-{r.quantile(.95):.2f}"
    return dict(
        baseline=name,
        false_alarms_healthy_plant1=int((~p1["inverter"].isin(WEAK_PLANT1)).sum()),
        weak_plant1_found=WEAK_PLANT1 <= set(p1["inverter"]),
        synthetic_passed=f"{int(synth['passed'].sum())}/{len(synth)}",
        scenario_A_detected_vs_planted_kwh=f"{planted_a['detected_kwh']}/{planted_a['planted_kwh']}",
        plant2_kwh_lost=int(p2["energy_lost_kwh"].sum()),
        noise_plant1_p5_p95=noise[1], noise_plant2_p5_p95=noise[2])


if __name__ == "__main__":
    data_dir, out_dir = sys.argv[1], sys.argv[2]
    clean = clean_all(data_dir)
    # Same test inverter for both methods; otherwise each method picks its own "healthiest" inverter
    # and the planted-fault results are not comparable.
    test_inverter = synthetic_test.pick_healthy_inverter(clean)
    rows = [evaluate("neighbours (used)", add_baseline, clean, test_inverter),
            evaluate("irradiation + temperature", make_physics_baseline(data_dir), clean, test_inverter)]
    result = pd.DataFrame(rows)
    result.to_csv(f"{out_dir}/baseline_comparison.csv", index=False)
    print(result.T.to_string(header=False))
