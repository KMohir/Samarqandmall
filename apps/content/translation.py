from modeltranslation.translator import translator, TranslationOptions
from .models import HomeSlider, NewsCategory, News, StaticPage, Contact


class HomeSliderTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle', 'button_text')


class NewsCategoryTranslationOptions(TranslationOptions):
    fields = ('name',)


class NewsTranslationOptions(TranslationOptions):
    fields = ('title', 'short_description', 'content', 'meta_title', 'meta_description')


class StaticPageTranslationOptions(TranslationOptions):
    fields = ('title', 'content', 'meta_title', 'meta_description')


class ContactTranslationOptions(TranslationOptions):
    fields = ('label', 'value')


translator.register(HomeSlider, HomeSliderTranslationOptions)
translator.register(NewsCategory, NewsCategoryTranslationOptions)
translator.register(News, NewsTranslationOptions)
translator.register(StaticPage, StaticPageTranslationOptions)
translator.register(Contact, ContactTranslationOptions)

