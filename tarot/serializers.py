from rest_framework import serializers

from .models import Card, Reading, ReadingCard
from .spreads import SPREADS


class CardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = [
            'slug', 'name_en', 'name_th', 'arcana', 'suit', 'number',
            'keywords_upright', 'keywords_reversed',
            'meaning_upright', 'meaning_reversed', 'image',
        ]


class ReadingCardSerializer(serializers.ModelSerializer):
    card = CardSerializer(read_only=True)

    class Meta:
        model = ReadingCard
        fields = ['position', 'position_label', 'is_reversed', 'card']


class ReadingSerializer(serializers.ModelSerializer):
    cards = ReadingCardSerializer(many=True, read_only=True)
    spread_name = serializers.SerializerMethodField()

    class Meta:
        model = Reading
        fields = ['id', 'question', 'spread', 'spread_name', 'created_at', 'cards']
        read_only_fields = ['id', 'created_at', 'cards']

    def get_spread_name(self, obj):
        return SPREADS.get(obj.spread, {}).get('name', obj.spread)

    def validate_spread(self, value):
        if value not in SPREADS:
            raise serializers.ValidationError(
                f'Unknown spread. Choose one of: {", ".join(SPREADS)}'
            )
        return value
