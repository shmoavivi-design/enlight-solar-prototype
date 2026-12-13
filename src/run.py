"""Run the whole pipeline with one command.

Usage (from the src folder):
    python run.py ../data ../docs ../outputs

Part A: data quality -> clean table -> baseline -> events and losses -> patterns -> planted-fault test.
Part B: one prompt per top-10 pattern (and the LLM answers if ANTHROPIC_API_KEY is set).
"""
import os
import sys
import pandas as pd

import data_quality
from load import load_plant
from clean import clean_all
from baseline import add_baseline
from events import find_events, loss_by_inverter
from patterns import find_patterns, inverter_site_link
import synthetic_test
import summarize


def main(data_dir, docs_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)

    print("1. Data quality: gaps and anomalies")
    gaps, anomalies = [], []
    for plant in (1, 2):
        gen, weather = load_plant(data_dir, plant)
        gaps += data_quality.find_gaps(plant, gen, weather)
        anomalies += data_quality.find_anomalies(plant, gen, weather)
    pd.DataFrame(gaps).to_csv(f"{out_dir}/data_gaps.csv", index=False)
    pd.DataFrame(anomalies).to_csv(f"{out_dir}/anomalies.csv", index=False)

    print("2. Clean table and baseline (median of producing neighbours)")
    clean = clean_all(data_dir)
    df = add_baseline(clean)

    print("3-4. Events, severity and energy lost")
    events = find_events(df)
    events.to_csv(f"{out_dir}/events.csv", index=False)
    loss_by_inverter(events).to_csv(f"{out_dir}/loss_by_inverter.csv", index=False)
    print(f"   {len(events)} events; by scope: {events['scope'].value_counts().to_dict()}")

    print("   Patterns: events that look like one problem are grouped; the top 10 go to Part B")
    patterns = find_patterns(events)
    patterns.to_csv(f"{out_dir}/patterns.csv", index=False)
    inverter_site_link(events).to_csv(f"{out_dir}/inverter_site_link.csv", index=False)
    patterns.head(10).to_csv(f"{out_dir}/top10_patterns.csv", index=False)
    print(f"   {len(patterns)} patterns; by type: {patterns['type'].value_counts().to_dict()}")

    print("5. Planted-fault test (checks the method without labels)")
    result = synthetic_test.run_all(clean)
    result.to_csv(f"{out_dir}/synthetic_test.csv", index=False)
    print(f"   {int(result['passed'].sum())} of {len(result)} scenarios behaved as expected")

    print("Part B. Prompts for the top 10 patterns (and summaries, if an API key is set)")
    summarize.main(docs_dir, out_dir)


if __name__ == "__main__":
    main(*sys.argv[1:4])
