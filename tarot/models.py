import uuid

from django.db import models


class Card(models.Model):
    class Arcana(models.TextChoices):
        MAJOR = 'major', 'Major Arcana'
        MINOR = 'minor', 'Minor Arcana'

    class Suit(models.TextChoices):
        WANDS = 'wands', 'ไม้เท้า (Wands)'
        CUPS = 'cups', 'ถ้วย (Cups)'
        SWORDS = 'swords', 'ดาบ (Swords)'
        PENTACLES = 'pentacles', 'เหรียญ (Pentacles)'

    slug = models.SlugField(unique=True)
    name_en = models.CharField(max_length=64)
    name_th = models.CharField(max_length=64)
    arcana = models.CharField(max_length=5, choices=Arcana.choices)
    suit = models.CharField(max_length=10, choices=Suit.choices, blank=True)
    number = models.PositiveSmallIntegerField(help_text='Major: 0–21, Minor: 1–14 (11=Page … 14=King)')
    keywords_upright = models.CharField(max_length=255)
    keywords_reversed = models.CharField(max_length=255)
    meaning_upright = models.TextField()
    meaning_reversed = models.TextField()
    image = models.CharField(max_length=255, blank=True, help_text='Path/URL of the card image (optional)')

    class Meta:
        ordering = ['arcana', 'suit', 'number']

    def __str__(self):
        return f'{self.name_en} ({self.name_th})'


class Reading(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    question = models.CharField(max_length=500, blank=True)
    spread = models.CharField(max_length=32)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.spread} @ {self.created_at:%Y-%m-%d %H:%M}'


class ReadingCard(models.Model):
    reading = models.ForeignKey(Reading, related_name='cards', on_delete=models.CASCADE)
    card = models.ForeignKey(Card, on_delete=models.PROTECT)
    position = models.PositiveSmallIntegerField()
    position_label = models.CharField(max_length=64)
    is_reversed = models.BooleanField(default=False)

    class Meta:
        ordering = ['position']
        unique_together = [('reading', 'position')]

    def __str__(self):
        return f'#{self.position} {self.card.name_en}{" (R)" if self.is_reversed else ""}'
