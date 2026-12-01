import unittest

from atribute_manager import add_attribute


class AttributeManagerTests(unittest.TestCase):
    def test_adds_field_without_changing_original(self):
        records = [{'name': 'Alice', 'age': 25}]
        result = add_attribute(
            records, 'adult', lambda record: record['age'] >= 18
        )
        self.assertEqual(result, [{'name': 'Alice', 'age': 25, 'adult': True}])
        self.assertEqual(records, [{'name': 'Alice', 'age': 25}])
