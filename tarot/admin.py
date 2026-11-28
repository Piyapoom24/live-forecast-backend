from django.contrib import admin

from .models import Card, Reading, ReadingCard

admin.site.site_header = 'Life Forecast Admin'
admin.site.site_title = 'Life Forecast'


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ['name_en', 'name_th', 'arcana', 'suit', 'number']
    list_filter = ['arcana', 'suit']
    search_fields = ['name_en', 'name_th', 'keywords_upright']


class ReadingCardInline(admin.TabularInline):
    model = ReadingCard
    extra = 0
    raw_id_fields = ['card']


@admin.register(Reading)
class ReadingAdmin(admin.ModelAdmin):
    list_display = ['id', 'spread', 'question', 'created_at']
    list_filter = ['spread']
    inlines = [ReadingCardInline]
