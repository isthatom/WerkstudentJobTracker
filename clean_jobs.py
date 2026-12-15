"""Prepare a job tracker workbook for reporting."""
import re

import pandas as pd

CITIES = {
    "Munich": "München",
    "Nuremberg": "Nürnberg",
    "Nuernberg": "Nürnberg",
    "Frankfurt am Main": "Frankfurt",
}


def extract_hourly_rate(value):
    """Accept a single explicit euro hourly rate. Keep ranges and missing pay null."""
    match = re.fullmatch(
        r"(\d+(?:[.,]\d{1,2})?)\s*(?:€|EUR)\s*/\s*(?:h|hr|hour)",
        str(value).strip(), re.I,
    )
    return float(match[1].replace(",", ".")) if match else None


def clean_jobs(raw):
    df = raw.copy()
    for column in df.select_dtypes(include=["object", "string"]):
        df[column] = df[column].map(lambda x: x.strip() if isinstance(x, str) else x)
    df["City"] = df["City"].replace(CITIES)
    # Preserve separate openings and status changes when no vacancy ID is available.
    df = df.drop_duplicates().copy()
    df["Hourly Rate (€)"] = df["Salary"].map(extract_hourly_rate).astype(float)
    dates = pd.to_datetime(df["Date Posted"], errors="coerce")
    df["Date Posted"] = dates
    df["Days Since Posted"] = (pd.Timestamp.today().normalize() - dates.dt.normalize()).dt.days
    df["Skill Count"] = df["Skills Required"].fillna("").map(
        lambda s: sum(bool(item.strip()) for item in str(s).split(","))
    )
    df["Applied?"] = df["Status"].isin(["Applied", "Interview", "Rejected"]).map(
        {True: "Yes", False: "No"}
    )
    return df.sort_values("Date Posted", ascending=False)


if __name__ == "__main__":
    source = pd.read_excel("jobs_raw.xlsx")
    result = clean_jobs(source)
    result.to_excel("jobs_clean.xlsx", index=False)
    print(f"Saved {len(result)} of {len(source)} rows to jobs_clean.xlsx")
