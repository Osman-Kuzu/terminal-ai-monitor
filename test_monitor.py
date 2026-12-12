import unittest

from monitor import summarize


class MonitorTest(unittest.TestCase):
    def test_peak_and_alert(self):
        rows = [
            {"process": "worker", "cpu": 91, "memory_mb": 10},
            {"process": "worker", "cpu": 81, "memory_mb": 14},
        ]
        self.assertEqual(summarize(rows, 90), 1)


if __name__ == "__main__":
    unittest.main()
