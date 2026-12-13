"""Part B: build one prompt per top-10 pattern, send it to the LLM, and collect the summaries.

Usage: python summarize.py <docs_dir> <outputs_dir>

- Prompts are always written to outputs/prompts/<pattern_id>.md (so they can be reviewed).
- If ANTHROPIC_API_KEY is set, each prompt is sent to the model and the answer is saved to
  outputs/responses/<pattern_id>.md.
- Without a key, answers can be placed in outputs/responses/ by hand (from any LLM chat);
  the script then only assembles them. The README says which way was used.
"""
import os
import sys
import pandas as pd
from doc_index import build_chunks, Retriever
from prompts import build_prompt, search_query

TOP_K = 6
MODEL = "claude-sonnet-4-5"


def overlapping_inverters(p, all_events):
    """Single-inverter patterns only: other inverters at the same plant whose own events overlap one of
    this pattern's events in time (e.g. two inverters that dropped together). A fact from the data."""
    if p["n_inverters"] != 1:
        return []
    mine = all_events[all_events["event_id"].isin(p["event_ids"].split())]
    others = all_events[(all_events["plant"] == p["plant"]) & (all_events["inverter"] != p["inverters"])]
    hit = set()
    for _, ev in mine.iterrows():
        overlap = others[(others["start"] <= ev["end"]) & (others["end"] >= ev["start"])]
        hit.update(overlap["inverter"])
    return sorted(hit)


def site_link_row(p, site_link):
    """Single-inverter patterns only: the inverter's days alone vs days as part of a site event."""
    if p["n_inverters"] != 1:
        return None
    row = site_link[(site_link["plant"] == p["plant"]) & (site_link["inverter"] == p["inverters"])]
    return row.iloc[0] if len(row) else None


TYPE_HE = {"site_recurring": "אתר, חוזר", "site_single": "אתר, יום אחד", "group": "קבוצת ממירים",
           "inverter_recurring": "ממיר, חוזר", "single": "אירוע בודד"}
SEVERITY_HE = {"low": "נמוכה", "medium": "בינונית", "high": "גבוהה"}


def overview_table(top):
    """A short Hebrew table of the top 10 patterns, shown above the summaries."""
    rows = ["| # | דפוס | סוג | ממירים | ימים | kWh | חומרה |", "|---|---|---|---|---|---|---|"]
    for i, p in enumerate(top.itertuples(), start=1):
        names = p.inverters.split(", ")
        inverters = f"{len(names)} ממירים" if len(names) > 3 else ", ".join(n[:5] for n in names)
        rows.append(f"| {i} | {p.pattern_id} | {TYPE_HE[p.type]} | {inverters} | {p.days} | "
                    f"{p.energy_lost_kwh:,.0f} | {SEVERITY_HE[p.severity]} |")
    return "\n".join(rows)


def call_llm(prompt):
    import anthropic                                   # only needed when a key is present
    client = anthropic.Anthropic()
    msg = client.messages.create(model=MODEL, max_tokens=800,
                                 messages=[{"role": "user", "content": prompt}])
    return msg.content[0].text


def main(docs_dir, out_dir):
    top = pd.read_csv(f"{out_dir}/top10_patterns.csv", parse_dates=["start", "end"])
    events = pd.read_csv(f"{out_dir}/events.csv", parse_dates=["start", "end"])
    site_link = pd.read_csv(f"{out_dir}/inverter_site_link.csv")
    chunks = build_chunks(docs_dir)
    chunks.to_csv(f"{out_dir}/doc_chunks.csv", index=False)
    retriever = Retriever(chunks)
    os.makedirs(f"{out_dir}/prompts", exist_ok=True)
    os.makedirs(f"{out_dir}/responses", exist_ok=True)

    log, summaries = [], []
    for _, p in top.iterrows():
        chunks = retriever.search(search_query(p), k=TOP_K)
        prompt = build_prompt(p, chunks, overlapping_inverters(p, events), site_link_row(p, site_link))
        with open(f"{out_dir}/prompts/{p['pattern_id']}.md", "w", encoding="utf-8") as f:
            f.write(prompt)

        resp_path = f"{out_dir}/responses/{p['pattern_id']}.md"
        if os.environ.get("ANTHROPIC_API_KEY"):
            with open(resp_path, "w", encoding="utf-8") as f:
                f.write(call_llm(prompt))
        if os.path.exists(resp_path):
            summaries.append(open(resp_path, encoding="utf-8").read().strip())

        log.append(dict(pattern_id=p["pattern_id"], query=search_query(p),
                        top_score=chunks["score"].max(),
                        retrieved=" | ".join(f"p.{p} {s}" for p, s in zip(chunks["page"], chunks["section"]))))

    pd.DataFrame(log).to_csv(f"{out_dir}/retrieval_log.csv", index=False)
    if summaries:
        with open(f"{out_dir}/summaries.md", "w", encoding="utf-8") as f:
            f.write("# Operations summaries - top 10 patterns\n\n" + overview_table(top) + "\n\n---\n\n"
                    + "\n\n---\n\n".join(summaries) + "\n")
    print(f"{len(top)} prompts written, {len(summaries)} summaries assembled")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
