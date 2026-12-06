import json
from pathlib import Path
import unittest
from learnequal import analyze

SAMPLE = json.loads(Path("example.json").read_text())


class AnalysisTest(unittest.TestCase):
    def test_behavior(self):
        report = analyze(SAMPLE)
        self.assertEqual([r["Minutes"] for r in report], [15, 25])
        filters = {**SAMPLE["filters"], "language": "SPANISH", "max_minutes": 15}
        self.assertEqual(len(analyze({**SAMPLE, "filters": filters})), 1)
        filters["max_minutes"] = 10
        self.assertEqual(analyze({**SAMPLE, "filters": filters}), [])
        filters["offline_only"] = "false"
        with self.assertRaises(ValueError):
            analyze({**SAMPLE, "filters": filters})

    def test_invalid_array_and_row(self):
        key = next(iter(SAMPLE))
        for data in [None, [], {}, {**SAMPLE, key: [None]},
                     {**SAMPLE, key: [{}] * 301}]:
            with self.subTest(data_type=type(data).__name__):
                with self.assertRaises(ValueError):
                    analyze(data)
