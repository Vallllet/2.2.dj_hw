from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Scope, Tag

class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        main_count = 0
        for form in self.forms:
            form.cleaned_data
            try:
                if form.cleaned_data['is_main']:
                    main_count += 1
            except KeyError:
                pass
        print(Article.tags)
        if main_count > 1:
            raise ValidationError('Основной тег может быть только один')
        if main_count == 0:
            raise ValidationError('Укажите основной тег')
        return super().clean()


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass
