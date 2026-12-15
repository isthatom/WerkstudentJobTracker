import unittest

import pandas as pd

from clean_jobs import clean_jobs, extract_hourly_rate


class TrackerTests(unittest.TestCase):
    def test_normalize_before_removing_duplicates(self):
        row = {"Job Title": "Analyst", "Company": "Example", "City": "Nürnberg",
               "Date Posted": "2026-01-02", "Status": "Rejected",
               "Salary": "Not listed", "Skills Required": "Python, , SQL"}
        result = clean_jobs(pd.DataFrame([
            row, dict(row, Company=" Example ", City="Nuremberg"),
            dict(row, City="Berlin"), dict(row, Status="Saved"),
        ]))
        self.assertEqual(len(result), 3)
        self.assertEqual(set(result["City"]), {"Nürnberg", "Berlin"})
        self.assertEqual(result["Applied?"].value_counts().to_dict(), {"Yes": 2, "No": 1})
        self.assertTrue(result["Hourly Rate (€)"].isna().all())
        self.assertTrue(result["Skill Count"].eq(2).all())

    def test_pay_units(self):
        self.assertEqual(extract_hourly_rate("16,50 €/h"), 16.5)
        self.assertEqual(extract_hourly_rate("14 €/hr"), 14)
        for value in [None, "1000 €/month", "14-16 €/h", "Not listed"]:
            self.assertIsNone(extract_hourly_rate(value))
