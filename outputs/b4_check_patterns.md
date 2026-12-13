# Manual check (B4) of two pattern summaries

Checked: `responses/P-Quc1T.md` and `responses/P-GROUP1.md`, each against its own prompt
(`prompts/P-Quc1T.md`, `prompts/P-GROUP1.md`): every number against FACTS, every cause and check
against the excerpt it cites. Prompt version: RULES_V2. Date: 12.12.2026.

## P-Quc1T (one inverter, plant 2, recurring)

| Claim in the summary | Source | Result |
|---|---|---|
| 22 events on 32 days, 15.5–17.6.2020, usually 08:00–14:45 | FACTS: events 22, days 32, first start / last end, typical hours | correct |
| drops and chronic weakness | FACTS: event kinds chronic, drop | correct |
| 15 days alone, 17 days as part of a site event | FACTS: days alone 15, with site 17 | correct |
| most other inverters at the site had overlapping events | FACTS: 20 inverters listed | correct |
| 35,698 kWh, 30.9%, about 6.5 days, high | FACTS | correct |
| Cause: string or module faults that monitoring alone does not detect accurately | p. 74 §9.1 ("inherent inaccuracies of data monitoring alone ... string- and module-level faults") | fully supported |
| Cause: inverter failure, one of the most frequent causes of performance loss | p. 13 §5.2 ("inverter failure ... one of the most frequent causes of PV system performance loss") | fully supported |
| Check: manual electrical testing (open-circuit voltage, operating current, I-V) | p. 74 §9.1.1 | fully supported |
| Check: aerial thermal imaging for string and module faults | p. 76 §9.1.2 | fully supported |
| Check: manufacturer's maintenance, re-torqueing fasteners, thermal imaging of connections | p. 13 §5.2 | fully supported |

Numbers 5/5 correct; claims 5/5 fully supported. AC-only caveat present. 158 words.

## P-GROUP1 (two inverters together, plant 1)

| Claim in the summary | Source | Result |
|---|---|---|
| 1BY6WEcLGh8j5v7 and bvBOhCH3iADSZry had events overlapping in time | FACTS: pattern type, inverters | correct |
| 7 events on 31 days, 17.5–17.6.2020, usually 08:00–15:00 | FACTS | correct |
| chronic weakness and drops, with their definitions | FACTS: event kinds | correct |
| possibly a shared cause | FACTS: pattern type ("possibly a shared cause") | correct, worded as a possibility |
| 31,870 kWh, 8.9%, about 5.8 days, high | FACTS | correct |
| Cause: string or module faults | p. 74 §9.1 | fully supported |
| Cause: inverter failure | p. 13 §5.2 | fully supported |
| Check: manual electrical testing | p. 74 §9.1.1 | fully supported |
| Check: aerial thermal imaging | p. 76 §9.1.2 | fully supported |
| Check: performance test - measure sunlight, temperature and output together, compare with the system's benchmark | p. 115 §Appendix B ("measure incident sunlight and simultaneously observe temperature and energy output ... compare readings with diagnostic benchmark") | fully supported |

Numbers 5/5 correct; claims 5/5 fully supported. AC-only caveat present. 159 words.

## Notes
- Not used on purpose: p. 12 §5.2 (inverter topology and cost, no cause or check) and the cost table on p. 13.
- P-GROUP1's FACTS do not split the loss between the two inverters, so the summary cannot say which one lost more.
- For single-inverter patterns, "days alone" + "days with a site event" can exceed "days with an event"
  (e.g. P-81aHJ: 9 + 7 > 13), because the pattern counts only the inverter's own events, while the
  site days come from site events. The summaries quote the numbers as given.
- Limitation, as before: the same model family wrote and checked the summaries.
