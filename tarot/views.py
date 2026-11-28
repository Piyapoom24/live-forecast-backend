from rest_framework import mixins, status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Card, Reading
from .serializers import CardSerializer, ReadingSerializer
from .services import DeckNotSeededError, draw_reading
from .spreads import SPREADS


@api_view(['GET'])
def spread_list(request):
    return Response([
        {'key': key, **spread, 'card_count': len(spread['positions'])}
        for key, spread in SPREADS.items()
    ])


class CardViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/cards/ (?arcana=major|minor&suit=cups) and /api/cards/<slug>/"""

    serializer_class = CardSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        qs = Card.objects.all()
        if arcana := self.request.query_params.get('arcana'):
            qs = qs.filter(arcana=arcana)
        if suit := self.request.query_params.get('suit'):
            qs = qs.filter(suit=suit)
        return qs


class ReadingViewSet(mixins.CreateModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    """
    POST /api/readings/       {"spread": "three", "question": "..."} → draws cards
    GET  /api/readings/<uuid>/ → fetch a saved reading (shareable link)
    """

    serializer_class = ReadingSerializer
    queryset = Reading.objects.prefetch_related('cards__card')

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            reading = draw_reading(**serializer.validated_data)
        except DeckNotSeededError as e:
            return Response({'detail': str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        reading = self.get_queryset().get(pk=reading.pk)
        return Response(self.get_serializer(reading).data, status=status.HTTP_201_CREATED)
