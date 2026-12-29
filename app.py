import io

import pandas as pd
from pyscript import document, when

# CSV column name -> label shown on the page
COLUMNS = {
    "gpa": "GPA",
    "study_hours": "Study hours per week",
    "study_days": "Study days per week",
    "sleep_hours": "Sleep hours per night",
    "qol": "Quality of life (1-10)",
}
RANGES = {
    "gpa": (0, 4),
    "study_hours": (0, 168),
    "study_days": (0, 7),
    "sleep_hours": (0, 24),
    "qol": (1, 10),
}


def clean(df):
    """Keep the needed columns and drop rows with missing or impossible values."""
    df.columns = df.columns.str.strip().str.lower()
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Your CSV is missing these columns: " + ", ".join(missing))
    data = df[list(COLUMNS)].apply(pd.to_numeric, errors="coerce")
    for col, (low, high) in RANGES.items():
        data = data[data[col].between(low, high)]
    if len(data) < 3:
        raise ValueError("At least 3 complete, valid rows are needed.")
    return data


def strength(r):
    size = abs(r)
    if size < 0.1:
        return "little or no"
    word = "weak" if size < 0.3 else "moderate" if size < 0.5 else "strong"
    return f"{word} {'positive' if r > 0 else 'negative'}"


def table(corr):
    head = "".join(f"<th>{label}</th>" for label in COLUMNS.values())
    rows = ""
    for a, label in COLUMNS.items():
        cells = ""
        for b in COLUMNS:
            r = corr.loc[a, b]
            if pd.isna(r):
                cells += "<td>n/a</td>"
                continue
            rgb = "46,125,190" if r >= 0 else "214,96,60"
            cells += f'<td style="background:rgba({rgb},{abs(r) * 0.6:.2f})">{r:.2f}</td>'
        rows += f"<tr><th>{label}</th>{cells}</tr>"
    return f"<table><tr><th></th>{head}</tr>{rows}</table>"


def ranked_pairs(corr):
    keys = list(COLUMNS)
    pairs = [
        (corr.loc[a, b], a, b)
        for i, a in enumerate(keys)
        for b in keys[i + 1:]
        if not pd.isna(corr.loc[a, b])
    ]
    pairs.sort(key=lambda p: abs(p[0]), reverse=True)
    return "".join(
        f"<li>{COLUMNS[a]} and {COLUMNS[b]}: {strength(r)} relationship (r = {r:.2f})</li>"
        for r, a, b in pairs
    )


@when("change", "#file")
async def analyze(event):
    status = document.querySelector("#status")
    results = document.querySelector("#results")
    results.hidden = True
    files = event.target.files
    if files.length == 0:
        return
    try:
        text = await files.item(0).text()
        raw = pd.read_csv(io.StringIO(text))
        total = len(raw)
        data = clean(raw)
        corr = data.corr()  # Pearson correlation
        document.querySelector("#matrix").innerHTML = table(corr)
        document.querySelector("#pairs").innerHTML = ranked_pairs(corr)
        status.textContent = (
            f"Analyzed {len(data)} students. Skipped {total - len(data)} incomplete or invalid rows."
        )
        results.hidden = False
    except Exception as error:
        status.textContent = f"Could not analyze this file. {error}"


document.querySelector("#file").disabled = False
document.querySelector("#status").textContent = "Ready. Choose a CSV file."
