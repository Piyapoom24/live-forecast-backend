from django.core.management.base import BaseCommand

from tarot.card_data import build_deck
from tarot.models import Card


class Command(BaseCommand):
    help = 'Create/update the 78 tarot cards. Safe to run repeatedly.'

    def handle(self, *args, **options):
        created = updated = 0
        for data in build_deck():
            slug = data.pop('slug')
            _, is_new = Card.objects.update_or_create(slug=slug, defaults=data)
            created += is_new
            updated += not is_new
        self.stdout.write(self.style.SUCCESS(
            f'Cards seeded: {created} created, {updated} updated (total {Card.objects.count()})'
        ))
