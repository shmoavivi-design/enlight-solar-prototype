"""Part B, step 1: split the O&M documents into small chunks and retrieve the relevant ones.

Each chunk keeps where it came from (document, page, section), so a summary can cite it.
Retrieval is plain TF-IDF word matching: simple, explainable, and enough for two documents.
"""
import re
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = {
    "O&M Best Practices (NREL 2018)": "om_best_practices_73822.pdf",
    "Understanding PV Performance (DOE 2021)": "understanding_pv_performance.pdf",
}
CHUNK_WORDS = 180          # target chunk size
MIN_PAGE_WORDS = 60        # skip near-empty pages (covers, figures)
# A numbered heading ("9.1 DC Array Inspection") or an appendix heading ("Appendix B. PV O&M ...").
HEADING = re.compile(r"^\s*(\d{1,2}(?:\.\d{1,2}){0,2}|Appendix [A-Z]\.)\s{1,80}([A-Z][^.]{2,80}?)\s*$")


def _page_texts(path):
    """Text of each page, keeping the line layout (needed to spot section headings)."""
    for i, page in enumerate(PdfReader(path).pages, start=1):
        yield i, page.extract_text(extraction_mode="layout")


def _printed_page(text):
    """The page number printed in the footer (e.g. '45' or 'vii'); falls back to None."""
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    for line in reversed(lines[-4:]):
        if re.fullmatch(r"\d{1,3}|[ivxlc]{1,6}", line):
            return line
    return None


def _is_front_or_back_matter(text):
    dots = text.count("....")
    lower = text.lower()
    return dots > 5 or "working group roster" in lower or lower.strip().startswith("references")


def build_chunks(doc_dir):
    rows = []
    for doc_name, file in DOCS.items():
        section = ""
        for pdf_page, text in _page_texts(f"{doc_dir}/{file}"):
            if len(text.split()) < MIN_PAGE_WORDS or _is_front_or_back_matter(text):
                continue
            page_label = _printed_page(text) or str(pdf_page)
            buffer, buffer_section = [], section
            for line in text.splitlines():
                m = HEADING.match(line)
                if m:                       # a new section starts: close the current chunk
                    _flush(buffer, rows, doc_name, pdf_page, page_label, buffer_section)
                    buffer = []
                    section = f"{m.group(1)} {m.group(2).strip()}"
                    buffer_section = section
                buffer.extend(line.split())
                # Past the target size, close the chunk at the end of a sentence, not mid-sentence.
                if len(buffer) >= CHUNK_WORDS and buffer[-1].endswith((".", ":", ";")):
                    _flush(buffer, rows, doc_name, pdf_page, page_label, buffer_section)
                    buffer, buffer_section = [], section
            _flush(buffer, rows, doc_name, pdf_page, page_label, buffer_section)
    df = pd.DataFrame(rows)
    df.insert(0, "chunk_id", [f"C{i:04d}" for i in range(len(df))])
    # Number the chunks inside each section, e.g. part 3 of 7, so pieces of one topic stay linked.
    grp = df.groupby(["doc", "section"])
    df["part"] = grp.cumcount() + 1
    df["parts_in_section"] = grp["chunk_id"].transform("size")
    return df


def _flush(words, rows, doc, pdf_page, page_label, section):
    if len(words) >= 25:                    # drop tiny fragments (headers, captions)
        rows.append(dict(doc=doc, pdf_page=pdf_page, page=page_label, section=section,
                         text=" ".join(words)))


class Retriever:
    def __init__(self, chunks):
        self.chunks = chunks.reset_index(drop=True)
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(self.chunks["text"])

    def search(self, query, k=5):
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        top = scores.argsort()[::-1][:k]
        out = self.chunks.iloc[top].copy()
        out["score"] = scores[top].round(3)
        return out
