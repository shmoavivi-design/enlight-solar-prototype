"""Part B: the text sent to the language model for each event.

Part B works on patterns (patterns.py): events that look like one problem are summarised together.

Three rules carry the 'responsible LLM use' requirement:
  1. What happened comes only from the FACTS block (numbers from our data).
  2. Causes and checks come only from the EXCERPTS block, each with its page and section.
  3. If the excerpts do not support a cause or a check, the model must say so instead of guessing.
"""

# Version 1 of the rules, kept for the prompt comparison (outputs/prompt_comparison.md). Not used by the code.
RULES_V1 = """You write a short operations summary for a solar plant technician (not a data scientist).
Write in Hebrew. Keep technical terms (inverter, string, soiling) in English where natural.

Rules - follow all of them:
1. "What happened" and "Energy lost" use ONLY the numbers in FACTS. Do not add or change numbers.
2. Possible causes and recommended checks must come ONLY from EXCERPTS.
   After every cause and every check, cite its source as [document, p. <page>, section <section>].
3. Do not use outside knowledge. If the EXCERPTS do not support a cause, write exactly:
   "אין במסמך מספיק מידע כדי להציע סיבה." The same for checks:
   "אין במסמך מספיק מידע כדי להמליץ על בדיקה."
4. Give 2-3 possible causes at most, and 2-3 checks at most. Fewer is fine if the excerpts support fewer.
5. Our data has AC output only. We cannot tell whether a problem sits in the inverter or in the panels
   before it, so do not claim one location for certain.
6. At most 180 words. Plain language.

Answer in exactly this structure:
### <event id> - <one-line title>
**מה קרה:** ...
**גודל האובדן:** ...
**סיבות אפשריות:** (numbered, each with a citation)
**בדיקות מומלצות:** (numbered, each with a citation)
"""

# Version 2 (used by the code). Changes after the manual check (B4): every claim must be fully supported
# by the excerpt it cites, no merging of ideas under one citation, and a short citation tag that the
# model copies from the excerpt header (see format_excerpts).
RULES_V2 = """You write a short operations summary for a solar plant technician (not a data scientist).
Write in Hebrew. Keep technical terms (inverter, string, soiling) in English where natural.

Rules - follow all of them:
1. "What happened" and "Energy lost" use ONLY the numbers in FACTS. Do not add or change numbers.
2. Possible causes and recommended checks must come ONLY from EXCERPTS.
   After every cause and every check, cite its source with the tag shown above that excerpt,
   for example [NREL, p. 25, §5.7.1] or [DOE, p. 10, §3.4].
3. Every cause and every check must be fully supported by the excerpt(s) you cite. If it is based on
   two excerpts, cite both. Do not merge ideas from different excerpts under one citation.
4. Do not use outside knowledge. If the EXCERPTS do not support a cause, write exactly:
   "אין במסמך מספיק מידע כדי להציע סיבה." The same for checks:
   "אין במסמך מספיק מידע כדי להמליץ על בדיקה."
5. Give 2-3 possible causes at most, and 2-3 checks at most. Fewer is fine if the excerpts support fewer.
6. Our data has AC output only. We cannot tell whether a problem sits in the inverter or in the panels
   before it, so do not claim one location for certain.
7. At most 180 words (citations included). Plain language.

Answer in exactly this structure:
### <pattern id> - <one-line title>
**מה קרה:** ...
**גודל האובדן:** ... (include the Equivalent from FACTS, in Hebrew)
**סיבות אפשריות:** (numbered, each with a citation)
**בדיקות מומלצות:** (numbered, each with a citation)
"""

SHORT_DOC = {"O&M Best Practices (NREL 2018)": "NREL", "Understanding PV Performance (DOE 2021)": "DOE"}

# A full inverter makes about 1,000 kWh in a midday hour and about 5,500 kWh in a day (same anchors as severity).
FULL_INVERTER_KWH_PER_HOUR = 1000
FULL_INVERTER_KWH_PER_DAY = 5500


def loss_equivalent(kwh):
    """Energy lost in a unit a technician can picture: hours or days of a full inverter's production."""
    if kwh < FULL_INVERTER_KWH_PER_HOUR:
        return "less than an hour of a full inverter's production"
    if kwh < FULL_INVERTER_KWH_PER_DAY:
        hours = round(kwh / FULL_INVERTER_KWH_PER_HOUR)
        return f"about {hours} hour{'' if hours == 1 else 's'} of a full inverter's production"
    return f"about {kwh / FULL_INVERTER_KWH_PER_DAY:.1f} days of a full inverter's production"


PATTERN_TEXT = {
    "site_recurring": "many inverters at the same site low at the same time, on many different days",
    "site_single": "many inverters at the same site low at the same time, on one day",
    "group": "a small group of inverters whose own events overlap in time on several days (possibly a shared cause)",
    "inverter_recurring": "one inverter with underperformance events on several different days",
    "single": "a single event",
}
KIND_TEXT = {
    "drop": "drop = output below 85% of the neighbouring inverters for at least 2 hours",
    "chronic": "chronic = daily output below 95% of the neighbouring inverters for at least 3 days in a row",
}


def describe_event(p, overlapping, site_link=None):
    """Turn one pattern row into plain-language facts. Nothing here is interpretation.
    site_link: the inverter's row from inverter_site_link.csv (single-inverter patterns only)."""
    kinds = [k.strip() for k in p["kinds"].split(",")]
    lines = [
        f"Pattern id: {p['pattern_id']}",
        f"Pattern type: {PATTERN_TEXT[p['type']]}",
        f"Plant: {p['plant']}",
        f"Inverters ({p['n_inverters']}): {p['inverters']}",
        f"First start: {p['start']}   Last end: {p['end']}",
        f"Days with an event: {p['days']}   Number of events: {p['n_events']}",
        "Event kinds: " + "; ".join(KIND_TEXT[k] for k in kinds),
        f"Typical hours of the events: {p['typical_hours']}",
        f"Expected energy: {p['expected_kwh']:,.0f} kWh   Actual: {p['actual_kwh']:,.0f} kWh",
        f"Energy lost: {p['energy_lost_kwh']:,.0f} kWh ({p['deficit_pct']}% below expected)",
        f"Equivalent: {loss_equivalent(p['energy_lost_kwh'])}",
        f"Severity: {p['severity']} (low < 2,000 kWh, medium 2,000-5,500, high > 5,500)",
    ]
    if site_link is not None:
        lines.append(f"Days with a problem alone: {site_link['days_alone']}; "
                     f"days as part of a site event: {site_link['days_with_site']}")
    if overlapping:
        lines.append("Other inverters with an event overlapping in time: " + ", ".join(overlapping))
    return "\n".join(lines)


# The search words for each event type are taken from section titles of the O&M guide.
# Searching with the symptom alone ("lower energy output") matched generic text such as insurance
# and introductions, because those words appear everywhere. The guide is written in terms of
# causes and actions, so we search with the titles of the sections that deal with each symptom.
# The model still writes only what the retrieved excerpts say.
SEARCH_SECTIONS = {
    "chronic": [            # persistent weakness of one inverter
        "5.7.1 Cleaning soiling",
        "5.5.3 Vegetation Management shading",
        "6.8 PV Module Degradation Rate",
        "9.1 DC Array Inspection 9.1.1 Manual Electrical Testing 9.1.2 Aerial Thermal Imaging",
    ],
    "drop": [               # sudden drop or outage of one inverter
        "6.7 Corrective Maintenance inverter",
        "5.2 Central String Inverter Configuration",
        "9.1.1 Manual Electrical Testing",
    ],
    "site_recurring": [     # many inverters low together, repeatedly
        "6.5 PV Plant Operations curtailment",
        "5.7 Environmental Conditions temperature",
        "9.3 Instrumentation 9.5 Quality of Monitoring Equipment communication",
        "6.7 Corrective Maintenance inverter",
    ],
}


def search_query(p):
    """Search words by pattern type. A group or a recurring inverter is searched like a chronic
    weakness, plus the drop words if it contains drops. A single event is searched by its kind."""
    kinds = [k.strip() for k in p["kinds"].split(",")]
    if p["type"] in ("site_recurring", "site_single"):
        sections = SEARCH_SECTIONS["site_recurring"]
    elif p["type"] in ("inverter_recurring", "group"):
        sections = SEARCH_SECTIONS["chronic"] + (SEARCH_SECTIONS["drop"] if "drop" in kinds else [])
    else:
        sections = SEARCH_SECTIONS[kinds[0]]
    return " ".join(sections)


def citation_tag(doc, page, section):
    """Short tag the model copies as the citation, e.g. [NREL, p. 25, §5.7.1] or [NREL, p. 107, §Appendix B]."""
    if section.startswith("Appendix"):
        number = section[:len("Appendix B")]
    else:
        number = section.split(" ")[0] if section else "n/a"
    return f"[{SHORT_DOC[doc]}, p. {page}, §{number}]"


def format_excerpts(chunks):
    parts = []
    for _, c in chunks.iterrows():
        section = c["section"] if isinstance(c["section"], str) else ""
        tag = citation_tag(c["doc"], c["page"], section)
        parts.append(f"{tag} section: {section or 'n/a'}\n{c['text']}")
    return "\n\n".join(parts)


def build_prompt(p, chunks, overlapping, site_link=None):
    return (f"{RULES_V2}\n\n=== FACTS ===\n{describe_event(p, overlapping, site_link)}\n\n"
            f"=== EXCERPTS ===\n{format_excerpts(chunks)}\n")
