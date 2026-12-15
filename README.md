# Werkstudent job tracker

How much of a salary comparison rests on disclosed pay? This Python pipeline prepares German working student listings for Excel and Power BI. It keeps unknown hourly rates blank, so the report can show how many records support each median.

## Example report · synthetic data

One run of the included generator produced the following results. The sample changes on each run and cannot support conclusions about the German labour market.

| Category | Records | With hourly rate | Median hourly rate |
|---|---:|---:|---:|
| Data / Analytics | 25 | 13 | €16 |
| IT Consulting / Business Analysis | 23 | 14 | €16 |
| Software Development | 32 | 17 | €15 |

Only 44 of 80 records had a usable rate. In the analytics group, nearly half the records were missing pay. A comparison of medians alone would hide that gap.

## Run locally

```bash
python -m pip install pandas openpyxl
python generate_sample_data.py
python clean_jobs.py
python -m unittest
```

Skip generation if you already have `jobs_raw.xlsx`. The generator refuses to overwrite it. Cleaning replaces `jobs_clean.xlsx`. Keep personal notes and application records out of public commits.

## Data decisions

- Trim whitespace and standardise city aliases before removing identical rows. Two openings at the same company can share a title. Counts represent records, since cross-platform listings may refer to the same vacancy.
- Parse single hourly amounts such as `16,50 €/h`. Leave ranges and monthly figures blank. Retain the original salary text for review.
- Treat rejection as evidence of an application. A saved vacancy alone does not count.

[Cleaning logic](clean_jobs.py) · [Regression tests](test_jobs.py) · [Sample generator](generate_sample_data.py)

## Build the Power BI report

Import `jobs_clean.xlsx` as **Jobs** and use Category as the matrix rows with these measures. Format coverage as a percentage.

```dax
Records = COUNTROWS(Jobs)

Rates Available = COALESCE(COUNT(Jobs[Hourly Rate (€)]), 0)

Pay Coverage = DIVIDE([Rates Available], [Records])

Median Hourly Rate = MEDIAN(Jobs[Hourly Rate (€)])
```

### Application Tracker

**Table visual:**
- Columns: `Job Title`, `Company`, `City`, `Status`, `Date Posted`, `Hourly Rate (€)`
- Add conditional formatting on `Status`:
  - Applied → Blue
  - Interview → Green
  - Rejected → Red

**Slicer — filter by Status:**
- Visual: Slicer
- Field: `Status`

**Line chart — Postings over time:**
- X-axis: `Date Posted` (by week)
- Y-axis: Count of `Job Title`



---

**Omkar Gunjal** · [LinkedIn](https://www.linkedin.com/in/gunjalomkar16/) · [GitHub](https://github.com/isthatom)

Selected work · [F1 analytics](https://github.com/isthatom/F1Dashbord) · [Job tracker](https://github.com/isthatom/WerkstudentJobTracker) · [ArbeitHelp](https://github.com/isthatom/ArbeitHelp) · [DataCleaner](https://github.com/isthatom/DataCleaner)
