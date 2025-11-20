from django.db import models


class TimeStampedModel(models.Model):
    """
    Abstract base model to track creation and update timestamps.
    """
    created_at = models.DateTimeField(auto_now_add=True, help_text="When the record was created.")
    updated_at = models.DateTimeField(auto_now=True, help_text="When the record was last updated.")

    class Meta:
        abstract = True


class Note(TimeStampedModel):
    """
    A personal note item, consisting of a title and body.
    """
    title = models.CharField(max_length=200, help_text="Short title for the note.")
    content = models.TextField(blank=True, help_text="Full note content. Can be empty.")
    is_archived = models.BooleanField(default=False, help_text="Whether the note is archived.")

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "Note"
        verbose_name_plural = "Notes"

    def __str__(self) -> str:
        return f"{self.title}"
