import unittest

from json_dict_processing import create_processor, extract_nested_value


class JsonProcessingTests(unittest.TestCase):
    def test_extracts_value_and_handles_incomplete_paths(self):
        source = {'birth': {'year': 0}, 'name': 'Alice'}
        self.assertEqual(extract_nested_value(source, ['birth', 'year']), 0)
        self.assertIsNone(extract_nested_value(source, ['birth', 'date']))
        self.assertIsNone(extract_nested_value(source, ['name', 'en']))

    def test_processor_applies_paths_and_transforms(self):
        process = create_processor({
            'name': ['profile', 'name'],
            'age': (['profile', 'age'], int),
        })
        self.assertEqual(
            process({'profile': {'name': 'Alice', 'age': '25'}}),
            {'name': 'Alice', 'age': 25},
        )

    def test_list_processor_handles_missing_list(self):
        process = create_processor({'name': ['profile', 'name']}, True)
        result = process([{'profile': {'name': 'Alice'}}])
        self.assertEqual(result, [{'name': 'Alice'}])
        self.assertEqual(process(None), [])
