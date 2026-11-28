import secrets

from django.db import transaction

from .models import Card, Reading, ReadingCard
from .spreads import REVERSED_CHANCE, SPREADS

_rng = secrets.SystemRandom()


class DeckNotSeededError(Exception):
    pass


@transaction.atomic
def draw_reading(spread: str, question: str = '') -> Reading:
    """Shuffle the deck, draw one card per spread position, and save the reading."""
    positions = SPREADS[spread]['positions']
    card_ids = list(Card.objects.values_list('id', flat=True))
    if len(card_ids) < len(positions):
        raise DeckNotSeededError('Deck is empty — run `python manage.py seed_cards`.')

    reading = Reading.objects.create(spread=spread, question=question)
    drawn = _rng.sample(card_ids, len(positions))
    ReadingCard.objects.bulk_create([
        ReadingCard(
            reading=reading,
            card_id=card_id,
            position=i,
            position_label=label,
            is_reversed=_rng.random() < REVERSED_CHANCE,
        )
        for i, (card_id, label) in enumerate(zip(drawn, positions), start=1)
    ])
    return reading
