from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register('cards', views.CardViewSet, basename='card')
router.register('readings', views.ReadingViewSet, basename='reading')

urlpatterns = [
    path('spreads/', views.spread_list, name='spread-list'),
    path('', include(router.urls)),
]
