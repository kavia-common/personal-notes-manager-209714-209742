from django.contrib import admin
from .models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    """Admin for Note model."""
    list_display = ("id", "title", "is_archived", "updated_at", "created_at")
    list_filter = ("is_archived",)
    search_fields = ("title", "content")
