from django.core.management import call_command
from rest_framework.test import APITestCase

from tarot.models import Card, Reading


class TarotApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_cards', verbosity=0)

    def test_deck_has_78_unique_cards(self):
        self.assertEqual(Card.objects.count(), 78)
        self.assertEqual(Card.objects.filter(arcana='major').count(), 22)

    def test_list_spreads(self):
        res = self.client.get('/api/spreads/')
        self.assertEqual(res.status_code, 200)
        self.assertIn('three', [s['key'] for s in res.json()])

    def test_create_reading_draws_unique_cards(self):
        res = self.client.post('/api/readings/', {'spread': 'love', 'question': 'เขาคิดยังไง'}, format='json')
        self.assertEqual(res.status_code, 201)
        body = res.json()
        self.assertEqual(len(body['cards']), 4)
        self.assertEqual(len({c['card']['slug'] for c in body['cards']}), 4)
        self.assertEqual([c['position_label'] for c in body['cards']],
                         ['ตัวคุณ', 'อีกฝ่าย', 'ความสัมพันธ์', 'แนวโน้ม'])

    def test_fetch_saved_reading(self):
        reading_id = self.client.post('/api/readings/', {'spread': 'single'}, format='json').json()['id']
        res = self.client.get(f'/api/readings/{reading_id}/')
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.json()['cards']), 1)

    def test_unknown_spread_rejected(self):
        res = self.client.post('/api/readings/', {'spread': 'nope'}, format='json')
        self.assertEqual(res.status_code, 400)
        self.assertEqual(Reading.objects.count(), 0)

    def test_filter_cards_by_suit(self):
        res = self.client.get('/api/cards/?suit=cups')
        self.assertEqual(len(res.json()), 14)
