# Prompt comparison: RULES_V1 vs RULES_V2

**What changed in V2** (`prompts.py`):
1. A new rule: every cause and check must be fully supported by the excerpt it cites. If a claim uses two
   excerpts, both are cited. Ideas from different excerpts may not be merged under one citation.
2. Short citation tags such as `[NREL, p. 25, §5.7.1]`. Each excerpt in the prompt is printed with its tag,
   so the model copies the tag instead of rebuilding a long reference.
3. The 180-word limit now states that citations count.

Both versions were run on the same FACTS and the same excerpts; only the rules and the citation format differ.
V1 answers: `responses_v1/`, `summaries_v1.md` (prompts: `prompts_v1/`). V2 answers: `responses/`, `summaries.md`.

| Event | Version | Words (incl. citations) | Citations | Claims fully supported / total |
|---|---|---|---|---|
| E001 | V1 | 223 | 6 | 4 / 6 |
| E001 | V2 | 178 | 6 | 6 / 6 |
| E005 | V1 | 219 | 6 | 4 / 6 |
| E005 | V2 | 180 | 6 | 6 / 6 |
| SITE2 | V1 | 211 | 4 | 2 / 4 |
| SITE2 | V2 | 173 | 5 | 4 / 4 |

V2 word counts include the loss equivalent added on 12.12.2026 ("about X days of a full inverter"); that
line holds no cause or check, so the support counts did not change.
Words are counted by splitting on spaces, with markdown and citations included.
A claim is one cause or one check. It counts as "fully supported" only if every part of it appears in the
excerpt(s) it cites.

## Claims that were not fully supported in V1

| Event | Claim (V1) | Problem | V2 |
|---|---|---|---|
| E001, E005 | Soiling lowers output, "especially when uneven" [p. 25] | The excerpt says uneven soiling causes hot-spot failures; it does not say uneven soiling lowers output more. | "Soiling lowers output; uneven soiling can also cause hot-spot failures." |
| E001, E005 | "Visual check of soiling and vegetation, cleaning per manufacturer" [p. 25 only] | Vegetation comes from p. 107, not p. 25. Two excerpts were merged under one citation. "Visual check" appears in neither excerpt. | Check: "Look for vegetation or new objects shading the array and move them if possible" [p. 107]. |
| SITE2 | Curtailment "by the grid" [p. 74] | The excerpt says "called-for curtailment". It does not say who calls for it. | "Called-for curtailment or interconnect limits" [p. 74]; also [p. 50]. |
| SITE2 | "Check the operations records for curtailment" [p. 50] | p. 50 says operations include managing curtailments. It does not recommend this check. | Replaced: include availability and inverter efficiency in the report [p. 84, §9.4], which the excerpt recommends. |

## Findings
- **Support**: every claim in V2 is fully backed by its excerpt (16/16 in these three events, against 10/16
  in V1). The new rule removed the two typical errors: merging two excerpts under one citation, and adding
  a small detail that the excerpt does not say.
- **Length**: with citations counted, V1 broke its own 180-word limit in all three events (211-223 words).
  Most of the difference came from the long citation format. V2 stays within the limit.
- **Refusal**: when only unrelated excerpts are given (batteries, insurance; `refusal_test/`), the answer
  keeps the facts and writes both "not enough information" sentences. It does not use the insurance excerpt
  that mentions lost production.
- **Limitation of this check**: the same model (Claude) wrote the summaries and judged their support. Only
  three events were checked, by hand. A second reviewer, or a check of every claim against its quoted
  sentence, would be stronger.
