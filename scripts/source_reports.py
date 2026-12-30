"""Extract preliminary reports from public issues. Never infer checks or credit."""
import csv
from dataclasses import dataclass
from datetime import datetime
from functools import cache
import io
import re
import subprocess
import unicodedata

# Only use fixed public source coordinates. Never fetch a URL supplied by an issue.
BOOK = "higher-topos-theory/bc43403cd19af649d796949ebb1c4121d042bc77/docs"
SHARED = "lean-formalizations/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers"
LEDGERS = {
    "htt": (f"{BOOK}/ledger.csv", "2017-04-09", 1730),
    "riehl-verity": (f"{SHARED}/rv.csv", "2025-06-05", 1097),
    "cisinski": (f"{SHARED}/cisinski.csv", "2026-07-30", 848),
}
LEDGER_STATUSES = ("proved", "reused", "refuted", "excluded", "planned", "blocked", "deferred", "external")


def printed_pages(data, expected):
    pages = {}
    for row in csv.DictReader(io.StringIO(data)):
        ref, page = row["ref"], int(row["printed_page"])
        if not ref or ref in pages or page < 1:
            raise ValueError("Invalid source coordinate in pinned ledger")
        pages[ref] = page
    if len(pages) != expected:
        raise ValueError("Incomplete pinned ledger")
    return pages


@cache
def ledger(slug):
    path, _, expected = LEDGERS[slug]
    url = f"https://raw.githubusercontent.com/higher-category-formalization/{path}"
    data = subprocess.check_output(["curl", "-fsS", "--retry", "3", "--max-time", "30", url])
    return printed_pages(data.decode("utf-8-sig"), expected)


BOOK_NAMES = {
    "htt": r"HTT|Higher Topos Theory",
    "riehl-verity": r"RV|Riehl(?:\s*[-–—&]\s*| and )Verity|Elements of (?:∞|Infinity)-Category Theory",
    "cisinski": r"Cisinski|Higher Categories and Homotopical Algebra",
    "synthetic-category-theory": r"CCW|Synthetic Category Theory|Cisinski[ ,–—-]+Cnossen[, &–—-]+(?:and )?Walde",
}
FINDING = re.compile(r"^\[(?:(?:implementation|formalization) )?finding\]", re.I)
HA = re.compile(r"\b(?:Higher Algebra|HA)\b", re.I)
REPOSITORY = {
    "higher-topos-theory": "lean-htt",
    "lean-formalizations": "lean-shared",
    "rzk-shott": "rzk-mrsk",
    "rzk-formalizations": "rzk-mrsk",
}
IMPLEMENTATION = {
    "lean-htt": r"Lean \(HTT Book\)|Lean HTT|HTT Book",
    "lean-shared": r"Lean \(Shared library\)|Lean shared|lean-formalizations",
    "lean-rzk-bridge": r"(?:Lean[-–— /↔]+Rzk|Rzk[-–— /↔]+Lean) bridge|rzk-lean-core/Bridge",
    "rzk-mrsk": r"Rzk|mRsk|mRzk|rzk-shott|rzk-formalizations",
}
ARXIV = re.compile(r"\barXiv:\s*(\d{4}\.\d{4,5}v\d+)\b", re.I)
REF = re.compile(r"(?<![\w.])([A-F1-9]\d?(?:\.\d{1,3}){1,3}(?:\.[ivxlcdm]+)?)"
                 r"(?:\s*[-–—]\s*((?:[A-F1-9]\d?\.)*(?:\d{1,3}|[ivxlcdm]+)))?(?!\w|\.\w)")
PRINTED = re.compile(r"\b(?:printed\s+(?:pp?\.?|pages?)|IAS\s+pp?\.)\s*:?\s*"
                     r"(\d{1,4})(?:\s*[-–—]\s*(\d{1,4}))?(?!\d)", re.I)
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
DATES = re.compile(rf"\b(?:\d{{4}}-\d\d-\d\d|\d{{1,2}} {MONTH} \d{{4}}|{MONTH} \d{{1,2}}, \d{{4}})\b", re.I)


def plain(text):
    # Keep link labels but discard destinations, hidden text and code blocks.
    text = re.sub(r"(?s)<!--.*?(?:-->|$)|```.*?(?:```|$)", " ", text)
    text = re.sub(r"\[([^\]\n]+)\]\(https?://[^)\s]+\)", r"\1", text)
    return text.replace("**", "").replace("`", "").replace("\r", "")


def literal(text):
    # Emit untrusted prose as a single Markdown table cell, never active markup.
    return "".join(f"&#{ord(c)};" if c in "&<>|[]*_`~$\\@#!" else c for c in text
                   if unicodedata.category(c) not in ("Cc", "Cf"))


def field(body, names):
    """Accept a Markdown heading and its first paragraph, or a one-line field."""
    m = re.search(rf"(?im)^(?:#{{1,6}}[ \t]+)?(?:{names})[ \t]*(?:[.:][ \t]*|\n+)", body)
    if m:
        value = body[m.end():].lstrip()
        if "\n" not in m[0]:
            return value.partition("\n")[0]
        return re.split(r"\n\s*\n|\n#", value, maxsplit=1)[0]
    return ""


def source_text(body):
    reference = field(body, r"(?:References?|Source|Location)(?: and (?:scope|convention))?|Book")
    # Prefer the cited passage to later examples and cross-references.
    if not reference:
        paragraphs = re.sub(r"(?m)^#{1,6} .*$", "", body).strip().split("\n\n")
        reference = next((p for p in paragraphs[:3] if PRINTED.search(p) and not p.startswith(("- ", "* "))),
                         paragraphs[0])
    return reference[:1600]


def identify(title, source):
    """Require a unique work. CCW takes precedence over the coauthor's surname."""
    text = f"{title} {source}"
    if re.search(r"\b(?:Lean HTT|Lean \(HTT Book\))", title, re.I):
        return "lean-htt"
    books = set()
    if re.search(rf"\b(?:{BOOK_NAMES['synthetic-category-theory']})\b", text, re.I):
        books.add("synthetic-category-theory")
        text = re.sub(BOOK_NAMES["synthetic-category-theory"], "", text, flags=re.I)
    for slug, pattern in BOOK_NAMES.items():
        if re.search(rf"\b(?:{pattern})\b", text, re.I):
            books.add(slug)
    if HA.search(text):
        return None if books or ARXIV.search(text) else "papers"
    if len(books) == 1:
        return books.pop()
    if not books and ARXIV.search(text):
        return "papers"
    if not books:
        for slug, pattern in IMPLEMENTATION.items():
            if re.search(rf"\b(?:{pattern})(?!\w)", title, re.I):
                return slug
    return None


DIAGNOSIS = re.compile(r"\b(?:errors?|omits?|missing|requires?|needs?|fails?|obstructs?|incompatible|incorrect|"
                       r"wrong|should|cannot|not|reversed|interchanged|instead|must|false|"
                       r"insufficient|misprint|gap|typo|discrepancy|corrected|confuses?)\b", re.I)
META = re.compile(r"\b(?:verified|verification|approved|confirmed|independently checked|checked by|"
                  r"human review|machine.checked|source erratum|maintainer|credit|tracker|agent|"
                  r"transcript|assignment|ledger|labels?|typeset page|reporter|claim to formalize)\b", re.I)


def diagnosis(body):
    """Look for a self-contained diagnosis in older, unstructured reports."""
    for paragraph in body.split("\n\n"):
        if paragraph.startswith(("#", ">", "    ")):
            continue
        for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z])", paragraph):
            # Drop a source citation ending in a colon, including PDF coordinates.
            if PRINTED.search(sentence) and ": " in sentence:
                sentence = sentence.split(": ", 1)[1]
            if (DIAGNOSIS.search(sentence) and 12 <= len(sentence) <= 280
                    and not META.search(sentence) and not PRINTED.search(sentence)
                    and not re.search(r"\bPDF\b|^(?:It|This|Its|That) ", sentence)):
                return sentence
    return ""


def summary(title, body, reference):
    """Select complete sentences giving the discrepancy or correction, not a verdict."""
    explicit = field(body, r"(?:Short )?Summary|Finding")
    # A citation often ends with '(PDF p. 123)).' followed by the diagnosis.
    explanation = ""
    page = PRINTED.search(reference)
    if page:
        tail = reference[page.end():]
        parts = re.split(r"(?<!\bp)\.\s+(?=[A-Z])", tail, maxsplit=1)
        if len(parts) == 2 and DIAGNOSIS.search(parts[1]):
            explanation = parts[1]
    problem = field(body, r"Discrepancy|Problem|Issue|Missing hypothesis(?: in [\w.]+)?")
    repair = field(body, r"(?:(?:Suggested|Proposed) )?(?:Correction|Repair|Fix|Qualification|Clarification)")
    # A descriptive subtitle is useful for older reports without structured sections.
    short = re.sub(r"^\[[^]]+\]\s*", "", title)
    subtitle = short.partition(":")[2] or short.partition(" — ")[2]
    if not subtitle and (DIAGNOSIS.search(short) or re.match(r"(?:Correct|Fix|Reverse|Swap|Use|Read|Cite) ", short)):
        subtitle = short
    # A title can state the correction more clearly than an isolated example in the body.
    fallback = (subtitle, diagnosis(body)) if DIAGNOSIS.search(subtitle) else (diagnosis(body), subtitle)
    for candidate in (explicit, explanation, problem, repair, *fallback):
        text = " ".join(candidate.split()).removeprefix("- ")
        if len(text) < 12 or re.search(r"https?://|www\.|@|<[/!a-zA-Z]|\]\(|\bPDF\b", text, re.I):
            continue
        sentences = []
        for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z]|\d+\. )", text):
            if (len(" ".join([*sentences, sentence])) > 280
                    or META.search(sentence) or sentence.startswith("Compare ")):
                break
            sentences.append(sentence)
            if len(sentences) == 2:
                break
        if sentences:
            result = " ".join(sentences)
            if candidate == subtitle and not result.endswith((".", "!", "?")):
                result += "."
            return literal(result)
    return None


def edition(text):
    dates = set()
    for date in DATES.findall(text):
        for fmt in ("%Y-%m-%d", "%d %B %Y", "%B %d, %Y"):
            try:
                dates.add(datetime.strptime(date, fmt).date().isoformat())
                break
            except ValueError:
                continue
        else:
            return None
    if len(dates) > 1:
        return None
    return dates.pop() if dates else ""


def passage(slug, title, reference):
    """Use a numbered title first. Expand abbreviated ranges only within one section."""
    cited = list(REF.finditer(PRINTED.split(reference, maxsplit=1)[0]))
    if len(list(REF.finditer(title))) > 1:
        # Separate passages can need separate corrections. Do not conflate them.
        return None
    match = REF.search(title) or REF.search(reference)
    if not match:
        return None
    first, last = match.groups()
    if cited and not any(first == m[1] or first.startswith(m[1] + ".") for m in cited) and slug != "papers":
        return None
    if last and "." not in last:
        last = first.rsplit(".", 1)[0] + "." + last
    if last and last.rsplit(".", 1)[0] != first.rsplit(".", 1)[0]:
        return None
    if last and first.split(".")[-1].isdigit() and last.split(".")[-1].isdigit():
        if int(last.split(".")[-1]) <= int(first.split(".")[-1]):
            return None
    if slug in LEDGERS and len(first.split(".")) != (4 if slug == "htt" else 3):
        if not (slug == "htt" and first.count(".") == 2 and f"§{first}" in title):
            return None
    return first, last


def page_label(slug, first, last, reference, body, title):
    """Quoted spans can include more than the ledger's starting pages."""
    printed = field(body, r"Printed pages?")
    citation = title + " " + reference + (f" printed p. {printed}" if printed else "")
    edition_field = field(body, "Edition")
    version = edition(citation + " " + edition_field)
    if version is None:
        return None
    if edition_field and not version and not (slug == "htt" and edition_field.upper() == "IAS"):
        return None
    if slug == "htt" and ((version and version != LEDGERS[slug][1]) or re.search(r"\b2012\b", citation)):
        return None
    spans = {(int(a), int(b or a)) for a, b in PRINTED.findall(citation)}
    if len(spans) > 1:
        return None
    pages = None
    if slug in LEDGERS and (not version or version == LEDGERS[slug][1]):
        # A different edition mentioned only by year is not a ledger match.
        years = set(re.findall(r"\b(?:19|20)\d{2}\b", citation))
        if years - {LEDGERS[slug][1][:4]}:
            return None
        pages = ledger(slug)
        if any(ref and ref not in pages for ref in (first, last)):
            if not (slug == "htt" and first.count(".") == 2 and not last):
                return None
    if spans:
        start, end = next(iter(spans))
        if start < 1 or end < start:
            return None
        if pages:
            for ref in (first, last):
                if not ref or ref not in pages or start <= pages[ref] <= end:
                    continue
                # A proof can continue beyond its numbered heading. Do not silently
                # substitute the heading page for the page cited by the reporter.
                if not (re.search(r"\b(?:proof|after|following)\b", citation, re.I) and pages[ref] < start):
                    return None
    elif pages and first in pages and (not last or last in pages):
        start, end = pages[first], pages[last or first]
        if end < start:
            return None
        version = LEDGERS[slug][1]
    else:
        return None
    label = f"p. {start}" if start == end else f"pp. {start}–{end}"
    if not spans:
        label += " (ledger)"
    if slug == "htt":
        return "IAS " + label
    return f"{version} · {label}" if version else label


def cited_versions(body):
    """Handle a list of explicitly dated page citations in a multi-edition report."""
    pairs = []
    for line in body.splitlines():
        if not re.match(r"^[-*] ", line) or not PRINTED.search(line):
            continue
        version = edition(line)
        pages = PRINTED.findall(line)
        if not version or len(pages) != 1:
            return None
        a, b = pages[0]
        if not 0 < int(a) <= int(b or a):
            return None
        pairs.append(f"{version} · " + (f"pp. {a}–{b}" if b else f"p. {a}"))
    return "<br>".join(pairs) if 0 < len(pairs) <= 3 else None


@dataclass(frozen=True)
class Report:
    slug: str
    ref: str
    location: str
    text: str


def implementation(title, body, repo):
    """Require an unambiguous destination for a report about code."""
    target = field(body, "Implementation")
    text = target or title
    if target in REPOSITORY:
        return REPOSITORY[target]
    # The core repository also hosts checker work. Its name alone is ambiguous.
    text = re.sub(r"\brzk-lean-core\b(?!/Bridge)", "", text, flags=re.I)
    matches = set()
    for slug, pattern in IMPLEMENTATION.items():
        text, count = re.subn(rf"\b(?:{pattern})(?!\w)", "", text, flags=re.I)
        if count:
            matches.add(slug)
    if not matches and not target:
        return REPOSITORY.get(repo)
    return next(iter(matches)) if len(matches) == 1 else None


def extract(item, repo=None):
    """Return the destination and, only for sufficiently sourced issues, a row."""
    title = plain(item["title"])
    body = plain(item.get("body") or "")
    reference = source_text(body)
    code = field(body, "Code|Declaration")
    slug = identify(title, reference)
    if code and (field(body, "Implementation") or FINDING.search(title)
                 or slug is None or slug in IMPLEMENTATION):
        slug = implementation(title, body, repo)
    labels = {label["name"].lower() for label in item["labels"]}
    tagged = re.search(r"\bsource (?:errat(?:um|a)|correction|clarification|scope)\b", title, re.I)
    trusted = item.get("author_association") in ("MEMBER", "OWNER", "COLLABORATOR")
    eligible = labels & {"finding", "source:erratum"} or (trusted and (tagged or FINDING.search(title)))
    if (not slug or not eligible
            or item.get("state_reason") in ("not_planned", "duplicate")
            or labels & {"duplicate", "invalid", "wontfix"}
            or re.search(r"^\[Lane [A-Z]\b", title, re.I)):
        return slug, None
    text = summary(title, body, reference)
    if not text:
        return slug, None
    if slug in IMPLEMENTATION:
        if not re.fullmatch(r"[\w./'-]{2,120}", code):
            return slug, None
        return slug, Report(slug, code, literal(code), text)

    if slug == "htt" and re.search(r"\bIAS\b|April (?:9, )?2017", reference, re.I):
        reference = re.split(r"\barXiv\b|\bMarch 2012\b", reference, maxsplit=1, flags=re.I)[0]
    reference = re.split(r"; compare\b", reference, maxsplit=1, flags=re.I)[0]
    ref = passage(slug, title, field(body, "Passage") or reference)
    if not ref:
        return slug, None
    first, last = ref
    display = first + ("–" + last.split(".")[-1] if last else "")
    # The ledger locates the parent item. Keep an explicit clause in the displayed passage.
    if not last:
        clause = re.search(rf"(?<![\w.]){re.escape(first)}(\((?:[a-z]|[ivx]+|\d{{1,3}})\))", title)
        if clause:
            display += clause[1]
    if slug == "papers" and HA.search(title + " " + reference):
        # HA has a catalog, not a page ledger. Require an explicit source page.
        label = page_label(slug, first, last, reference, body, title)
        if not label or len(first.split(".")) != 4:
            return slug, None
        return slug, Report(slug, first, f"HA · {display}<br>{label}", text)
    if slug == "papers":
        ids = set(ARXIV.findall(title + " " + reference))
        # Papers cite article pages, including 'arXiv:...vN, pp. 40–41'.
        if len(ids) != 1:
            return slug, None
        article = ids.pop()
        reference = re.sub(rf"({re.escape(article)},? (?:[^,]{{1,60}}, )?)(?=pp?\.)", r"\1printed ", reference)
        display = f"arXiv:{article} · {display}"
    label = page_label(slug, first, last, reference, body, title)
    if not label and slug == "synthetic-category-theory" and not PRINTED.search(reference):
        label = cited_versions(body)
    if not label:
        return slug, None
    return slug, Report(slug, first, f"{display}<br>{label}", text)
