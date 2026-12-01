import unittest

from laureates_configs import process_orgs, process_persons, process_year


class LaureateConfigTests(unittest.TestCase):
    def test_process_year(self):
        for date, expected in [
            ('1943-11-07', 1943),
            ('1922-00-00', 1922),
            ('0000-00-00', None),
            ('invalid', None),
            (None, None),
        ]:
            with self.subTest(date=date):
                self.assertEqual(process_year(date), expected)

    def test_person_fields(self):
        person = process_persons({
            'id': '1',
            'knownName': {'en': 'Alice'},
            'gender': 'female',
            'birth': {
                'date': '1943-11-07',
                'place': {'country': {'en': 'A'}, 'countryNow': {'en': 'B'}},
            },
            'nobelPrizes': [{'awardYear': '2001'}],
        })
        self.assertEqual(person['id'], '1')
        self.assertEqual(person['name'], 'Alice')
        self.assertEqual(person['gender'], 'female')
        self.assertEqual(person['birth_year'], 1943)
        self.assertEqual(person['country_birth'], 'A')
        self.assertEqual(person['country_now'], 'B')
        self.assertEqual(person['prizes_relevant'][0]['award_year'], 2001)

    def test_organization_fields(self):
        org = process_orgs({
            'id': '2',
            'orgName': {'en': 'Example Organization'},
            'founded': {
                'date': '1991-00-00',
                'place': {'country': {'en': 'A'}},
            },
        })
        self.assertEqual(org, {
            'id': '2',
            'name': 'Example Organization',
            'founded_year': 1991,
            'country_founded': 'A',
            'country_now': None,
            'prizes_relevant': [],
        })
