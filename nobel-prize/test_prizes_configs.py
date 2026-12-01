import unittest

from prizes_configs import prize_processor


class PrizeConfigTests(unittest.TestCase):
    def test_prize_fields(self):
        process = prize_processor()
        prizes = process([{
            'prizeAmount': 10000000,
            'prizeAmountAdjusted': 12000000,
            'awardYear': '2001',
            'category': {'en': 'Physics'},
            'prizeStatus': 'received',
            'motivation': {'en': 'for a discovery'},
        }])
        self.assertEqual(prizes, [{
            'prize_amount': 10000000,
            'prize_amount_adjusted': 12000000,
            'award_year': 2001,
            'category_en': 'Physics',
            'prize_status': 'received',
            'motivation': 'for a discovery',
        }])

    def test_missing_prize_fields(self):
        self.assertIsNone(prize_processor()([{}])[0]['award_year'])
        prizes = prize_processor()([{'motivation': {'se': 'text'}}])
        self.assertIsNone(prizes[0]['motivation'])
