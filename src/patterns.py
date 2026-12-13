"""Patterns: which events belong together.

Events are found one by one (events.py). A pattern groups the events that look like one problem:
  - site_recurring : site events of one plant on several days (many inverters low together)
  - site_single    : site events of one plant on a single day, as one row
  - group          : a few inverters (2-3) whose inverter events overlap in time on several days
  - inverter_recurring : one inverter with inverter events on several different days
  - single         : an event that belongs to no pattern
The top 10 for Part B are chosen from patterns, so each problem counts once.

For every inverter we also report how its problems relate to the site:
  days_alone     = days with an inverter event (the plant was fine around it)
  days_with_site = days with a site event that included this inverter
"""
import pandas as pd
from events import SEVERITY_BINS, SEVERITY_LABELS

MIN_DAYS_RECURRING = 3     # an inverter with events on >= 3 different days is a recurring pattern
MIN_DAYS_TOGETHER = 2      # two inverters with overlapping events on >= 2 days belong together
MAX_GROUP_SIZE = 3         # larger groups are left to the site logic (>= 4 others low = site event)


def _days(ev):
    """All calendar days an event touches (a chronic event spans several days)."""
    return {d.date() for d in pd.date_range(ev["start"].normalize(), ev["end"].normalize(), freq="D")}


def _median_clock(times):
    minutes = (times.dt.hour * 60 + times.dt.minute).median()
    minutes = int(round(minutes / 15) * 15)
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def _pattern_row(pid, ptype, events):
    days = set().union(*[_days(e) for _, e in events.iterrows()])
    lost = events["energy_lost_kwh"].sum()
    expected = events["expected_kwh"].sum()
    return dict(
        pattern_id=pid, type=ptype, plant=int(events["plant"].iloc[0]),
        inverters=", ".join(sorted(events["inverter"].unique())),
        n_inverters=events["inverter"].nunique(), days=len(days), n_events=len(events),
        kinds=", ".join(sorted(events["kind"].unique())),
        start=events["start"].min(), end=events["end"].max(),
        typical_hours=f"{_median_clock(events['start'])}-{_median_clock(events['end'])}",
        expected_kwh=round(expected), actual_kwh=round(events["actual_kwh"].sum()),
        energy_lost_kwh=round(lost), deficit_pct=round(100 * lost / expected, 1) if expected else None,
        severity=pd.cut([lost], SEVERITY_BINS, labels=SEVERITY_LABELS)[0],
        event_ids=" ".join(events["event_id"]))


def _groups(inv_events):
    """Union of inverter pairs whose events overlap in time on >= MIN_DAYS_TOGETHER days."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            x = parent[x]
        return x

    for plant, ev in inv_events.groupby("plant"):
        rows = list(ev.itertuples())
        together = {}
        for i, a in enumerate(rows):
            for b in rows[i + 1:]:
                if a.inverter == b.inverter or a.start > b.end or b.start > a.end:
                    continue
                overlap = pd.date_range(max(a.start, b.start).normalize(), min(a.end, b.end).normalize(), freq="D")
                key = tuple(sorted((a.inverter, b.inverter)))
                together.setdefault(key, set()).update(d.date() for d in overlap)
        for (x, y), days in together.items():
            if len(days) >= MIN_DAYS_TOGETHER:
                parent[find(x)] = find(y)
    groups = {}
    for x in parent:
        groups.setdefault(find(x), set()).add(x)
    return [g for g in groups.values() if 2 <= len(g) <= MAX_GROUP_SIZE]


def find_patterns(events):
    rows, used = [], set()

    # 1. Site events per plant: on several days -> site_recurring; on one day -> site_single (one row).
    for plant, s in events[events["scope"] == "site"].groupby("plant"):
        ptype = "site_recurring" if s["start"].dt.date.nunique() >= 2 else "site_single"
        rows.append(_pattern_row(f"P-SITE{plant}", ptype, s))
        used.update(s.index)

    inv = events[(events["scope"] == "inverter")]
    # 2. Small groups of inverters failing together on several days.
    for k, members in enumerate(_groups(inv), start=1):
        ev = inv[inv["inverter"].isin(members)]
        rows.append(_pattern_row(f"P-GROUP{k}", "group", ev))
        used.update(ev.index)

    # 3. One inverter with events on several different days.
    rest = inv[~inv.index.isin(used)]
    for (plant, name), ev in rest.groupby(["plant", "inverter"]):
        n_days = len(set().union(*[_days(e) for _, e in ev.iterrows()]))
        if n_days >= MIN_DAYS_RECURRING and len(ev) >= 2:
            rows.append(_pattern_row(f"P-{name[:5]}", "inverter_recurring", ev))
            used.update(ev.index)

    # 4. Everything else is a single event.
    for idx, e in events[~events.index.isin(used)].iterrows():
        rows.append(_pattern_row(f"P-{e['event_id']}", "single", events.loc[[idx]]))

    return pd.DataFrame(rows).sort_values("energy_lost_kwh", ascending=False).reset_index(drop=True)


def inverter_site_link(events):
    """Per inverter: on how many days it had problems alone, and on how many as part of a site event."""
    out = []
    for (plant, name), ev in events.groupby(["plant", "inverter"]):
        alone = set().union(set(), *[_days(e) for _, e in ev[ev["scope"] == "inverter"].iterrows()])
        with_site = set().union(set(), *[_days(e) for _, e in ev[ev["scope"] == "site"].iterrows()])
        out.append(dict(plant=plant, inverter=name, days_alone=len(alone - with_site),
                        days_with_site=len(with_site), days_both=len(alone & with_site),
                        lost_kwh_alone=int(ev.loc[ev["scope"] == "inverter", "energy_lost_kwh"].sum()),
                        lost_kwh_with_site=int(ev.loc[ev["scope"] == "site", "energy_lost_kwh"].sum())))
    return pd.DataFrame(out).sort_values(["plant", "lost_kwh_alone"], ascending=[True, False])
