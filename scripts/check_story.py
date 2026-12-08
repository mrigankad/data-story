#!/usr/bin/env python3
"""Profile a CSV and lint a one-page data story written in markdown.

Usage:
    python check_story.py data.csv story.md
    python check_story.py data.csv story.md --allow-derived
    python check_story.py data.csv --profile-only

The profile step reads the CSV with the standard library only. It reports each
column's type (int, float, date, bool, text or empty), nulls, min and max for
numbers and dates, and distinct count for text. It also names the data shape
(time series, comparison, relationship, distribution or categories) and the
chart types that fit that shape.

The story step checks the layout in references/story-template.md: a question,
a headline with a number that appears in the data, a chart section that names
a chart type, exactly three supporting points, caveats, and a method section
that names the file and the row count.

Checks: CSV header and rows, ragged rows, nulls above 20 percent, duplicate
column names, shape, headline number in the data, question, chart named and
fitting the shape, three supporting points, caveats present, method names the
file and row count, word count, and dashes.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import csv
import os
import re

DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
NULL_TOKENS = {"", "na", "n/a", "null", "none", "nan", "-"}
BOOL_TOKENS = {"true", "false", "yes", "no"}
DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
INT_RE = re.compile(r"^[+-]?\d+$")
NUM_IN_HEADLINE_RE = re.compile(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)?")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")

EXPECTED_CHARTS = {
    "time series": {"line", "area", "column", "bar", "table"},
    "comparison": {"bar", "column", "dot", "slope", "table"},
    "relationship": {"scatter", "heatmap", "table"},
    "distribution": {"histogram", "box", "dot", "table"},
    "categories": {"bar", "column", "pie", "table"},
}
CHART_PATTERNS = [
    ("line", r"\blines?\b"),
    ("area", r"\barea\b"),
    ("column", r"\bcolumns?\b"),
    ("bar", r"\bbars?\b"),
    ("scatter", r"\bscatter"),
    ("histogram", r"\bhistogram"),
    ("heatmap", r"\bheat ?map\b"),
    ("box", r"\bbox( ?plot)?\b"),
    ("dot", r"\bdot( ?plot)?\b"),
    ("slope", r"\bslope\b"),
    ("pie", r"\bpie\b"),
    ("table", r"\btable\b"),
]


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)

    def print(self):
        for status, msg in self.rows:
            print(f"{status:<4} {msg}")
        print(f"Score: {self.score()}/100")


def clean_num(text):
    t = text.strip().replace(",", "")
    if t.endswith("%"):
        t = t[:-1]
    try:
        return float(t)
    except ValueError:
        return None


def infer_type(values):
    non_null = [v.strip() for v in values if v.strip().lower() not in NULL_TOKENS]
    if not non_null:
        return "empty"
    if all(v.lower() in BOOL_TOKENS for v in non_null):
        return "bool"
    if all(DATE_RE.match(v) for v in non_null):
        return "date"
    if all(INT_RE.match(v.replace(",", "")) for v in non_null):
        return "int"
    if all(clean_num(v) is not None for v in non_null):
        return "float"
    return "text"


def profile_columns(header, rows):
    cols = []
    for i, raw_name in enumerate(header):
        values = [r[i] if i < len(r) else "" for r in rows]
        kind = infer_type(values)
        non_null = [v.strip() for v in values if v.strip().lower() not in NULL_TOKENS]
        nulls = len(values) - len(non_null)
        info = {
            "name": raw_name.strip() or f"column {i + 1}",
            "type": kind,
            "count": len(values),
            "nulls": nulls,
            "null_pct": (100.0 * nulls / len(values)) if values else 0.0,
            "distinct": len(set(non_null)),
            "min": None,
            "max": None,
            "values": non_null,
        }
        if kind in ("int", "float"):
            nums = [n for n in (clean_num(v) for v in non_null) if n is not None]
            if nums:
                info["min"], info["max"] = min(nums), max(nums)
        elif kind == "date" and non_null:
            info["min"], info["max"] = min(non_null), max(non_null)
        cols.append(info)
    return cols


def data_shape(cols):
    dates = [c for c in cols if c["type"] == "date"]
    nums = [c for c in cols if c["type"] in ("int", "float")]
    cats = [c for c in cols if c["type"] in ("text", "bool") and 1 < c["distinct"] <= 20]
    if dates:
        return "time series"
    if cats and nums:
        return "comparison"
    if len(nums) >= 2:
        return "relationship"
    if len(nums) == 1:
        return "distribution"
    return "categories"


def fmt(value):
    if value is None:
        return "-"
    if isinstance(value, float) and value.is_integer():
        return f"{int(value)}"
    if isinstance(value, float):
        return f"{value:.4g}"
    return str(value)


def report_profile(report, header, rows, path):
    if not header or not any(h.strip() for h in header):
        report.add("FAIL", f"{os.path.basename(path)} has no header row")
        return None, None
    if not rows:
        report.add("FAIL", f"{os.path.basename(path)} has a header but no data rows")
        return None, None
    report.add("OK", f"{len(rows)} data rows, {len(header)} columns in {os.path.basename(path)}")

    ragged = sum(1 for r in rows if len(r) != len(header))
    if ragged:
        report.add("WARN", f"{ragged} rows have a different number of fields than the header")
    else:
        report.add("OK", "every row has the same number of fields as the header")

    lowered = [h.strip().lower() for h in header]
    dupes = sorted({h for h in lowered if lowered.count(h) > 1 and h})
    if dupes:
        report.add("WARN", f"duplicate column names: {', '.join(dupes)}")

    cols = profile_columns(header, rows)
    for c in cols:
        if c["type"] in ("int", "float"):
            detail = f"min {fmt(c['min'])}, max {fmt(c['max'])}"
        elif c["type"] == "date":
            detail = f"min {c['min']}, max {c['max']}"
        else:
            detail = f"{c['distinct']} distinct"
        line = (f"column {c['name']}: {c['type']}, {c['count']} values, "
                f"{c['nulls']} nulls, {detail}")
        if c["null_pct"] > 20:
            report.add("WARN", f"{line} (over 20 percent nulls)")
        else:
            report.add("OK", line)

    shape = data_shape(cols)
    report.add("OK", f"shape: {shape}; charts that fit: "
                     f"{', '.join(sorted(EXPECTED_CHARTS[shape]))}")
    return cols, shape


def find_section(sections, pattern):
    for title, body in sections:
        if re.search(pattern, title, re.I):
            return body
    return None


def split_h2(lines):
    sections = []
    current = None
    for ln in lines:
        m = HEADING_RE.match(ln)
        if m and len(m.group(1)) == 2:
            current = (m.group(2), [])
            sections.append(current)
        elif current is not None:
            current[1].append(ln)
    return sections


def headline_of(lines):
    for ln in lines:
        m = re.match(r"^#\s+(.+?)\s*$", ln)
        if m:
            return m.group(1)
    return None


def headline_numbers(text):
    found = []
    for m in NUM_IN_HEADLINE_RE.finditer(text):
        raw = m.group(0).replace(",", "")
        decimals = len(raw.split(".")[1]) if "." in raw else 0
        found.append((float(raw), decimals, m.group(0)))
    return found


def find_in_data(n, decimals, cols):
    tol = 1e-9 if decimals == 0 else 0.5 * 10 ** (-decimals) + 1e-9
    for c in cols:
        if c["type"] not in ("int", "float"):
            continue
        for raw in c["values"]:
            v = clean_num(raw)
            if v is None:
                continue
            for cand in (v, v * 100, v / 100):
                if abs(cand - n) <= tol:
                    return c["name"]
    return None


def chart_named(text):
    best = None
    for name, pattern in CHART_PATTERNS:
        m = re.search(pattern, text, re.I)
        if m and (best is None or m.start() < best[1]):
            best = (name, m.start())
    return best[0] if best else None


def word_count(text):
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])


def lint_story(report, story_path, csv_path, rows, cols, shape, allow_derived):
    with open(story_path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    sections = split_h2(lines)

    # Headline with a number from the data
    headline = headline_of(lines)
    if headline is None:
        report.add("FAIL", "no headline: start the story with one '# ' line that states the answer")
    else:
        numbers = headline_numbers(headline)
        if not numbers:
            report.add("FAIL", "headline has no number; state the answer with the number")
        else:
            matched, missing = [], []
            for n, d, raw in numbers:
                col = find_in_data(n, d, cols) if cols else None
                (matched if col else missing).append((raw, col))
            if matched:
                raw, col = matched[0]
                report.add("OK", f"headline number {raw} is in the data (column {col})")
            else:
                status = "WARN" if allow_derived else "FAIL"
                report.add(status, "headline number(s) not found in the data: "
                                   + ", ".join(r for r, _ in missing)
                                   + ("; if derived, show the calculation in Method" if allow_derived
                                      else "; use a number that is in the data or pass --allow-derived"))
            if matched:
                for raw, _ in missing:
                    report.add("WARN", f"headline number {raw} is not a value in the data")

    # Question
    q_body = find_section(sections, r"^question")
    if q_body is None:
        report.add("FAIL", "missing section: Question")
    else:
        first = next((ln.strip() for ln in q_body if ln.strip()), "")
        report.add("OK", "section present: Question")
        if first.endswith("?"):
            report.add("OK", "question is one sentence ending in ?")
        else:
            report.add("WARN", "question should be one sentence ending in a question mark")

    # Chart
    chart_body = find_section(sections, r"chart|visual|figure")
    if chart_body is None:
        report.add("FAIL", "missing section: Chart")
    else:
        body_text = " ".join(chart_body)
        name = chart_named(body_text)
        if name is None:
            report.add("FAIL", "Chart section does not name a chart type (line, bar, scatter and so on)")
        elif cols is None or name in EXPECTED_CHARTS.get(shape, set()):
            report.add("OK", f"chart named: {name}, fits the data shape")
        else:
            report.add("WARN", f"chart named: {name}, but the data is a {shape}; "
                               f"expected one of {', '.join(sorted(EXPECTED_CHARTS[shape]))}")

    # Supporting points
    sp_body = find_section(sections, r"supporting|finding|points?")
    if sp_body is None:
        report.add("FAIL", "missing section: Supporting points")
    else:
        bullets = [ln for ln in sp_body if BULLET_RE.match(ln)]
        if len(bullets) == 3:
            report.add("OK", "three supporting points")
        else:
            report.add("FAIL", f"{len(bullets)} supporting points; write exactly three")

    # Caveats
    cv_body = find_section(sections, r"caveat|limit")
    if cv_body is None:
        report.add("FAIL", "missing section: Caveats")
    else:
        bullets = [ln for ln in cv_body if BULLET_RE.match(ln)]
        if bullets:
            report.add("OK", f"caveats present ({len(bullets)})")
        else:
            report.add("WARN", "Caveats section has no bullets; name at least one limit of the data")

    # Method
    md_body = find_section(sections, r"method|source|how we")
    if md_body is None:
        report.add("FAIL", "missing section: Method")
    else:
        method_text = " ".join(md_body)
        base = os.path.basename(csv_path)
        if base in method_text:
            report.add("OK", f"method names the file {base}")
        else:
            report.add("WARN", f"method does not name the file {base}")
        if rows is not None:
            n_rows = len(rows)
            if re.search(rf"\b{n_rows}\b|\b{n_rows:,}\b", method_text):
                report.add("OK", f"method states the row count ({n_rows})")
            else:
                report.add("WARN", f"method does not state the row count ({n_rows})")

    # Length and dashes
    words = word_count(text)
    if words > 400:
        report.add("WARN", f"story is {words} words; a one-page story is about 400 or fewer")
    else:
        report.add("OK", f"story is {words} words")
    dash_lines = [i + 1 for i, ln in enumerate(lines) if DASH_RE.search(ln)]
    if dash_lines:
        report.add("WARN", f"dash characters on lines {', '.join(map(str, dash_lines[:5]))}; use commas or colons")
    else:
        report.add("OK", "no en or em dashes")


def main():
    ap = argparse.ArgumentParser(description="Profile a CSV and lint a data story.")
    ap.add_argument("csv", help="path to the CSV file")
    ap.add_argument("story", nargs="?", help="path to the story markdown")
    ap.add_argument("--profile-only", action="store_true", help="profile the CSV and skip the story")
    ap.add_argument("--allow-derived", action="store_true",
                    help="a headline number missing from the data is a WARN, not a FAIL")
    args = ap.parse_args()

    report = Report()
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            rows = [r for r in reader if any(cell.strip() for cell in r)]
    except OSError as exc:
        report.add("FAIL", f"cannot read CSV: {exc}")
        report.print()
        return
    except csv.Error as exc:
        report.add("FAIL", f"CSV parse error: {exc}")
        report.print()
        return

    cols, shape = report_profile(report, header, rows, args.csv)

    if args.profile_only or not args.story:
        if not args.story and not args.profile_only:
            report.add("WARN", "no story file given; profile only")
        report.print()
        return

    if not os.path.isfile(args.story):
        report.add("FAIL", f"cannot read story: {args.story}")
        report.print()
        return

    lint_story(report, args.story, args.csv, rows, cols, shape, args.allow_derived)
    report.print()


if __name__ == "__main__":
    main()
