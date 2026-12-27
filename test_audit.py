import csv
import unittest
from xml.etree import ElementTree
import audit


class AuditTests(unittest.TestCase):
    def setUp(self):
        with (audit.ROOT / "trials.csv").open(encoding="utf8") as source:
            self.rows = list(csv.DictReader(source))

    def test_summary(self):
        results = list(audit.summarise(audit.validate(self.rows)))
        self.assertEqual([r[-1] for r in results], [36.6, 34.6, 39, 39.6])
        self.assertEqual(results[0][5], 2)
        self.assertAlmostEqual(results[3][-2] - results[0][-2], 2.2)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            audit.validate(self.rows + self.rows[:1])

    def test_missing(self):
        with self.assertRaises(ValueError):
            audit.validate(self.rows[:-1])

    def test_mismatched_total(self):
        self.rows[0]["total"] = "39"
        with self.assertRaises(ValueError):
            audit.validate(self.rows)

    def test_bounds(self):
        self.rows[0].update(strategy="26", total="51")
        with self.assertRaises(ValueError):
            audit.validate(self.rows)

    def test_chart(self):
        root = ElementTree.fromstring(audit.chart(audit.load()))
        self.assertEqual(len(root.findall(".//{*}circle")), 20)
