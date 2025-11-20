from rest_framework import serializers
from .models import Note


# PUBLIC_INTERFACE
class NoteSerializer(serializers.ModelSerializer):
    """
    Serializer for the Note model providing basic validation.
    """
    class Meta:
        model = Note
        fields = ["id", "title", "content", "is_archived", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_title(self, value: str) -> str:
        """
        Ensure title is non-empty after trimming and not overly long (enforced by model).
        """
        if not value or not value.strip():
            raise serializers.ValidationError("Title must not be empty.")
        return value.strip()

    def validate(self, attrs):
        """
        Additional cross-field validation can be added here.
        """
        return attrs
