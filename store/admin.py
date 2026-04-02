from django.contrib import admin
from django.utils.html import mark_safe

from .models import Book, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    def cover_preview(self, obj: Book) -> str:
        """Render a small thumbnail in the changelist."""
        if not obj.cover:
            return "No image"
        return mark_safe(
            f"<img src='{obj.cover.url}' alt='{obj.title}' style='height:40px;width:auto;' />"
        )

    list_display = [
        "title",
        "cover_preview",
        "author",
        "category",
        "price",
        "stock",
        "created_at",
    ]
    cover_preview.short_description = "Cover"
    list_filter = ["category", "created_at"]
    search_fields = ["title", "author", "description"]
