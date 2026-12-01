import unittest

from aggregations import describe, top_n


class AggregationTests(unittest.TestCase):
    def test_statistics_ignore_missing_values(self):
        records = [{'age': 25}, {'age': None}, {'age': 30}, {'age': 50}, {}]
        self.assertEqual(
            describe(records, 'age'),
            {'count': 3, 'mean': 35, 'median': 30, 'max': 50},
        )

    def test_statistics_for_empty_sample(self):
        self.assertEqual(
            describe([], 'age'),
            {'count': 0, 'mean': None, 'median': None, 'max': None},
        )

    def test_top_n_breaks_ties_by_name(self):
        self.assertEqual(top_n({'UK': 3, 'France': 3, 'USA': 10}, 2), [
            ('USA', 10),
            ('France', 3),
        ])
