from .models import Country, City, Hotel, Room
from modeltranslation.translator import TranslationOptions,register

@register(Country)
class ProductTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class ProductTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Hotel)
class ProductTranslationOptions(TranslationOptions):
    fields = ('hotel_name', 'hotel_descriptions', 'address')


@register(Room)
class ProductTranslationOptions(TranslationOptions):
    fields = ('room_descriptions',)

