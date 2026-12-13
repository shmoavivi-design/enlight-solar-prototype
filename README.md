# Solar inverter underperformance – prototype

Finds inverters that produce less than their neighbours, estimates the energy lost, and writes short,
document-grounded summaries of the ten biggest problems for an O&M technician.
Full tables and reasoning: [DETAILS.md](DETAILS.md).

## How to run

```
pip install -r requirements.txt
cd src
python run.py ../data ../docs ../outputs
```
About a minute; rewrites `outputs/`. The LLM is called only if `ANTHROPIC_API_KEY` is set.
`python compare_baselines.py ../data ../outputs` (~2.5 min) creates `baseline_comparison.csv`.
Check files (`refusal_test/`, `prompt_comparison.md`, `b4_check_patterns.md`, `*_v1`) are not produced by `run.py` and are left untouched.

## Where each requirement is answered

| Requirement | Output (`outputs/`) | Code (`src/`) |
|---|---|---|
| A1 Data: structure, gaps, anomalies, sanity checks | `data_gaps.csv`, `anomalies.csv` | `load.py`, `data_quality.py` |
| A2 Expected production per inverter | baseline in the pipeline | `clean.py`, `baseline.py` |
| A3 Events: inverter, start, end, severity | `events.csv` | `events.py` |
| A4 Energy lost per event and per inverter | `events.csv`, `loss_by_inverter.csv` (inverters not listed had no events – no loss) | `events.py` |
| A5 Why reasonable, where it fails, testing without labels | `synthetic_test.csv`, `baseline_comparison.csv` | `synthetic_test.py`, `compare_baselines.py` |
| B1 Chunking and retrieval | `doc_chunks.csv`, `retrieval_log.csv` | `doc_index.py` |
| B2–B3 Grounded summaries of the 10 biggest problems | `summaries.md`, `prompts/` | `patterns.py`, `prompts.py`, `summarize.py` |
| B4 Checking the summaries | `b4_check_patterns.md`, `prompt_comparison.md`, `refusal_test/` | – |

## Data findings

- **Plant 1's DC is 10× its AC** – physically impossible; AC matches an independent counter. → AC only.
- **Plant 1 uses a different date format** – a library guess silently misreads a third of the rows. → explicit formats and a join check.
- **Missing is not zero** – four plant-2 inverters were silent for ~9 days but kept producing (their counters rose).
  Counted as zero, that is a fake loss of ~177,000 kWh. → gaps are never counted as loss.
- **Plant 2 shuts down many inverters at midday**, rising with sun and panel heat – a real loss with an unknown cause.

## Method

1. **Expected output** = median AC of the inverters producing at the same plant at the same moment. Weather hits all
   of them together and cancels out; the median ignores the few that are down. (An irradiation model was also tested:
   noisier, see DETAILS.)
2. **Events**: a *drop* (< 85% for ≥ 2 h) or a *chronic* weakness (daily < 95% for ≥ 3 days). If ≥ 4 other inverters
   are low at the same time, it is a *site event*. Thresholds were set so that healthy inverters raise no alarms.
3. **Energy lost** = Σ (expected − actual) × 0.25 h, on existing samples only – a minimum estimate.
4. **Severity** by kWh: low < 2,000 (≈ under 2 h of a full inverter), medium < 5,500 (≈ a day), high above.
5. **Patterns** group the 245 events into 19 problems (recurring site, site one day, group, recurring inverter, single), so the
   top 10 are ten different problems.

## Results

- **Plant 2:** midday shutdowns on 24 days, usually 10:15–14:00 – ~617,000 kWh, by far the costliest problem; plus
  several inverters with recurring problems of their own (Quc1Tz ~35,700 kWh).
- **Plant 1:** two inverters, weak from the first day and failing together (~31,900 kWh); the other 20 are clean.
- **Top 10:** P-SITE2, P-Quc1T, P-GROUP1, P-Et9kg, P-81aHJ, P-LYwnQ, P-rrq4f, P-Wcxss, P-LlT2Y, P-SITE1.

## Testing without labels

- Healthy inverters raise **no events** and the two weak inverters are found. Thresholds were chosen for this:
  85%/2 h is the most sensitive setting with zero false alarms (80% and 70% also give zero but miss milder drops).
- **Planted faults** in a copy of the data: 4 of 5 behave as expected; a 3-hour outage is measured to within 0.2%.
  The one failure (3% weakness, should not be found) was flagged in a week the inverter was already slightly weak:
  the 95% threshold sits close to natural noise. Kept on purpose: a lower threshold would miss the twins at 92–93%.

## Part B

- PDFs split into ~180-word chunks that keep page and section; TF-IDF retrieval with search words from the guide's own section titles.
- The model gets facts from our data and six excerpts; every cause and check must be backed by what it cites, or it
  says there is not enough information. Summaries in Hebrew, ≤ 180 words.
- **Checks:** numbers and citations verified by hand; a refusal test with irrelevant excerpts; a second prompt version
  raised fully supported claims from ~2/3 to all.
- No API key was available: code builds the prompts, and each was answered by Claude reading only that prompt.

## Limitations

- Energy lost is a minimum: gaps and moments when most of a plant is down are not counted. The irradiation model
  counts ~203,000 kWh more in plant 2 (+27%), part of it possibly its own bias at strong midday sun.
- AC only: without valid DC an inverter fault cannot be told from a panel fault.
- The 95% chronic threshold is close to natural variation; drops under 2 hours are missed.
- Thresholds were chosen on the same data they are evaluated on, so the reported numbers are optimistic. A real test
  needs unseen data (another month) or the O&M fault log. Summaries were checked on a few examples only.

## Open questions and next steps

- **For the company:** cause of plant 2's shutdowns (heat, curtailment, communication)? PPA price per kWh?
- **With another week:** irradiation model as a fallback when a plant is down; more pattern types (fixed hour,
  gradual worsening, spreading); retrieval by meaning; thresholds learned from real fault labels.
- **Data:** plant 2 DC looks valid (AC/DC 0.979): use it to tell inverter faults from panel faults. In plant 1
  TOTAL_YIELD is reliable (never decreases; 15-min steps match AC×0.25, median diff 1.6 kWh), so short gaps there
  could be filled from the counter instead of skipped.
- **Extending the system:** a real-time AI agent that cross-checks monitoring, weather, the fault log and the manuals
  and briefs the technician – most useful where there is a lot of text and several systems; a database of past
  faults to ground thresholds, causes and checks.

## Use of AI and time spent

Claude (chat) for analysis, method decisions and writing; Claude Code for running and editing the code and for
answering the Part B prompts. I reviewed every decision and can explain every line. Time spent: about 5–6 hours (more than the suggested 3,
by choice: the extra time went to validation, the alternative-baseline comparison and the patterns layer).
