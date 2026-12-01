import unittest

from dataset_helpers import (
    aggregate_records,
    filter_records,
    group_by_attributes,
)


class DatasetHelperTests(unittest.TestCase):
    def test_filter(self):
        records = [{'age': 25}, {'age': 30}]
        older_people = filter_records(records, lambda row: row['age'] > 25)
        self.assertEqual(older_people, records[1:])
        self.assertEqual(filter_records([], bool), [])

    def test_group_by_multiple_fields(self):
        alice = {'name': 'Alice', 'country': 'USA', 'age': 25}
        charlie = {'name': 'Charlie', 'country': 'USA', 'age': 25}
        bob = {'name': 'Bob', 'country': 'UK'}
        self.assertEqual(
            group_by_attributes([alice, bob, charlie], ['country', 'age']),
            {('USA', 25): [alice, charlie], ('UK', None): [bob]},
        )

    def test_aggregate(self):
        result = aggregate_records([1, 2], {'count': len, 'sum': sum})
        self.assertEqual(result, {'count': 2, 'sum': 3})
