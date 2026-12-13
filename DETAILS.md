# Details – findings, decisions and checks

The README is the short version. This file keeps the full tables and reasoning behind it.

## 1. Data findings (A1)

Two plants, 22 inverters each, one weather sensor each, every 15 minutes, 15.5–17.6.2020.
No empty values or duplicates, but nine issues; three of them would have produced wrong results silently.

| Finding | What would go wrong | What we did |
|---|---|---|
| Plant 1's generation file uses `01-06-2020`, the others `2020-06-01` | As text, no row joins the weather; a library guess reads 1–12 June as January (23,098 rows), with no error | Explicit format per file; coverage check after every join (stops if > 1% unmatched) |
| DC is 10× AC in plant 1 (AC/DC = 0.098 on every inverter; plant 2: 0.979) | Every inverter looks like it loses 90% | AC only. AC matches the independent `DAILY_YIELD` counter and plant 2's scale |
| `TOTAL_YIELD` (plant 2) jumps to 2.2 billion kWh and dips 1,161 times, recovering within 2 h in 95% of cases | Wrong energy | Not used per sample; its long-run increase is accurate and was used once (below) |
| `DAILY_YIELD` resets at ~01:00–02:00, not midnight | The first value of a day is yesterday's total | Not used for energy; energy = AC × 0.25 h |
| Irradiation is in kW/m² (0–1.22), not W/m² | Thresholds off by 1,000 | Noted |
| Four plant-2 inverters silent ~8.75 days (20.5–29.5) | Counted as zero: a fake loss of ~177,000 kWh | Missing is never zero. Their lifetime counters rose ~70,000 kWh each in that window: they were producing |
| Zero output in strong sun, plant 2: ~30% of samples at 11:00–13:00, rising with irradiation and panel temperature, often 7–10 inverters together, DC also 0 | Thousands of alerts for one phenomenon | Site events (below). Not random communication loss, which would spread over all hours; heat trips or grid curtailment are plausible – an open question |

Sanity checks passed: no production at night; summed AC equals `DAILY_YIELD`; healthy inverters within ±3% of
the plant median over the month.

**Gaps** (`data_gaps.csv`, one row per continuous gap):

| Plant | Gap | Count | Total | Daytime | Longest |
|---|---|---|---|---|---|
| 1 | one inverter silent | 167 | 174.5 h | 14 h | 3.5 h |
| 1 | whole plant silent | 9 | 26.5 h | 8 h | 8.75 h |
| 1 | weather sensor silent | 8 | 20.5 h | 7.75 h | 7 h |
| 2 | one inverter silent | 14 | 1,000 h | 506.5 h | 210 h (4 inverters, 20.5–29.5) |
| 2 | whole plant / weather sensor silent | 5 / 5 | 1.25 h each | 1 h | 15 min |

Plant 1's gaps are mostly at night; the only gap that matters is the four plant-2 inverters.

**Anomalies** (`anomalies.csv`) – "field" anomalies are what the tool should find, "data" anomalies are fixed or ignored:

| Plant | Anomaly | Count | Total | Inverters / days | Kind | What we did |
|---|---|---|---|---|---|---|
| 1 | zero output in strong sun | 15 | 15.5 h | 9 / 7 | field | only two runs ≥ 2 h: the two weak inverters on 14.6 |
| 2 | zero output in strong sun | 543 | 931 h | 22 / 32 of 34 | field | the recurring site event |
| 2 | `TOTAL_YIELD` going down | 486 | 290 h | 22 / every day | data | counter not used per sample |
| 2 | irradiation at night | 15 | 10.5 h | sensor / 13 | data | ≤ 0.003 kW/m²; ignored |
| 2 | production at night | 14 | 3.5 h | 14 / one moment | data | ≤ 2 kW, one moment – a logging glitch; ignored |
| 1 | generation row without weather | 1 | 15 min | – | data | skipped |

Anomaly lists catch loud problems (zeros). Quiet ones – an inverter at 75% of its neighbours – need the baseline.

## 2. Thresholds and how they were chosen

Principle: measure how much a healthy inverter varies, and put the threshold outside that range.

- **Drop: < 85% of expected for ≥ 2 h.** Single samples are noisy (7% of healthy samples < 90%). On the 20 healthy
  plant-1 inverters: 90%/1 h → 16 false alarms; 90%/2 h → 2; 85%/1 h → 6; **85%/2 h → 0**.
  80% and 70% also give 0 but miss milder drops – the least strict setting with zero false alarms was taken.
- **Chronic: daily ratio < 95% for ≥ 3 days.** A healthy inverter is below 97% on 5% of days and below 93% on 1%;
  the two weak plant-1 inverters sit at 92–93%. 95% lies between them; 90% would miss them.
- **Site event: ≥ 4 other inverters low together.** Plant 2 shows two groups – 1–2 inverters low (~38% of the time)
  or 7–10 (~32%); 3–4 is a valley (~4% each).
- **Severity by kWh lost** – a business choice, not a statistical one. A full inverter makes ~1,000 kWh per midday
  hour and ~5,500 kWh per day: low < 2,000 (≈ under two hours), medium 2,000–5,500 (≈ up to a day), high > 5,500.
- **Patterns**: an inverter with events on ≥ 3 different days is recurring; 2–3 inverters with overlapping events on
  ≥ 2 days are a group (4+ together is already a site event).
- **Baseline needs ≥ 11 of 22 inverters producing**; otherwise there is nothing reliable to compare with
  (86 moments in plant 2, ~8% of its sunny time).

## 3. Patterns – a grouping step between events and the top 10

245 events are grouped into 19 patterns, so that each problem is counted once in the top 10:

| Type | Rule | Example |
|---|---|---|
| site_recurring | site events of a plant on ≥ 2 days | plant 2 midday shutdowns, 24 days |
| site_single | site events of a plant on one day, as one row | plant 1, 7.6 |
| group | 2–3 inverters with overlapping events on ≥ 2 days | plant 1: bvBOh + 1BY6 |
| inverter_recurring | one inverter with events on ≥ 3 days | plant 2: Quc1Tz, 22 events |
| single | everything else | |

`inverter_site_link.csv`: for each inverter, days with a problem alone and days as part of a site event
(the pattern counts only the inverter's own events, while site days come from site events, so the two can add up to more than the pattern's days). It is passed to the LLM as a fact.

## 4. Alternative baseline (`compare_baselines.py` → `baseline_comparison.csv`)

Expected output from irradiation and panel temperature (expected AC = irradiation × (a + b × temperature), fitted per
plant; in plant 1 output falls ~0.43% per °C). Full pipeline run with both, planted faults on the same inverter:

| | Neighbours (used) | Irradiation + temperature |
|---|---|---|
| False alarms on healthy plant-1 inverters | 0 | 1 |
| Two weak plant-1 inverters found | yes | yes |
| Planted-fault test | 4/5 | 4/5 (same failure) |
| "70% for 2 days": detected vs planted kWh | +32% | +46% |
| Noise (normal sample ratio, 5th–95th pct), plant 1 / plant 2 | 0.88–1.11 / 0.79–1.08 | 0.85–1.13 / 0.60–1.20 |
| Plant 2 energy lost | 767,000 kWh (minimum) | 971,000 kWh |

Neighbours share the same conditions at the same moment; one sensor measures them at one point, through a formula
that also over-predicts at strong midday sun (so part of the 971,000 may be bias). The irradiation model is better
only when most of a plant is down. Caveat: thresholds were chosen for the neighbour method. A first run picked a
different test inverter per method and wrongly suggested 5/5 for the irradiation model.

## 5. Planted-fault test (`synthetic_test.csv`)

On the healthiest plant-1 inverter (zBIq…), in a copy of the data:

| Scenario | Should be found | Result |
|---|---|---|
| Off for 3 hours | yes | found, exact dates, 3,074 vs 3,081 kWh |
| 90% for a week | yes | found, exact dates, +8% kWh |
| 70% for 2 days | yes | found, one day early, +32% kWh (the day before was already weak) |
| 80% for 1 hour | no | not found |
| 97% for the whole month | no | flagged one week – that week the inverter was naturally at 90–96% |

The 95% chronic threshold sits close to natural variation; kept on purpose (better flag a borderline weakness than
miss one). Results were identical on two machines with different library versions, apart from 1 kWh rounding.

## 6. Part B

- **Chunks**: never cross a page (one page to cite) or a section heading (one topic); ~180 words, ending at a
  sentence; each keeps document, printed page, section and part k of n. Whole sections were rejected: they range
  from 1 to ~50 pages.
- **Retrieval**: TF-IDF. The symptom alone ("lower output") matched insurance and introductions, so search words come
  from titles of the guide's own sections per pattern type (e.g. 5.7.1 Cleaning and 9.1 DC Array Inspection for a
  weakness; 5.2 inverters and 6.7 Corrective Maintenance when drops are involved). Six excerpts each.
- **Prompt rules** (`RULES_V2`): numbers only from FACTS; causes and checks only from excerpts, each fully supported
  by what it cites; short citations [NREL, p. 25, §5.7.1]; a fixed sentence when the excerpts do not support an
  answer; AC-only caveat; loss also as time of a full inverter (computed in code); ≤ 180 words ("short" in the brief,
  about one phone screen); Hebrew.
- **LLM step**: no API key. Code builds each prompt; each was answered separately by Claude (via Claude Code)
  reading only that prompt file. With `ANTHROPIC_API_KEY`, `summarize.py` calls the API.

**Checks (B4)**

- First version, three summaries (E001, E005, SITE2, on the earlier event list): all numbers correct; the model
  merged two excerpts into one check under one citation (vegetation is on p. 107, cited as p. 25). The rule was fixed.
- Prompt v1 → v2 (`prompt_comparison.md`): claims fully supported 4/6 → 6/6, 4/6 → 6/6, 2/4 → 4/4; words
  223 → 178, 219 → 180, 211 → 173. "Claims fully supported" doubles as a simple quality metric.
- Refusal test (`refusal_test/`): only irrelevant excerpts → the exact "not enough information" sentences, and a
  tempting insurance excerpt was ignored.
- Current top 10 (`b4_check_patterns.md`): P-Quc1T and P-GROUP1 – numbers 5/5, claims fully supported 5/5. In SITE2 a
  check citing a definition (remote resets, p. 9) was removed because the excerpt does not recommend it.
- Limits: few summaries checked, by the same model family that wrote them.
