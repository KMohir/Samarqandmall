from modeltranslation.translator import translator, TranslationOptions
from .models import Category, Tenant, TenantPromotion


class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)


class TenantTranslationOptions(TranslationOptions):
    fields = ('name', 'description', 'short_description', 'meta_title', 'meta_description')


class TenantPromotionTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


translator.register(Category, CategoryTranslationOptions)
translator.register(Tenant, TenantTranslationOptions)
translator.register(TenantPromotion, TenantPromotionTranslationOptions)

