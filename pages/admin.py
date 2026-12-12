from django.contrib import admin
from .models import Page

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "order",
        "created",
        "updated",
    )

    ordering = ("order",)

    search_fields = (
        "title",
    )