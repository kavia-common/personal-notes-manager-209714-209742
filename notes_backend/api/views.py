from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import generics
from drf_yasg.utils import swagger_auto_schema

from .models import Note
from .serializers import NoteSerializer


@api_view(['GET'])
def health(request):
    """
    Simple health check endpoint.
    """
    return Response({"message": "Server is up!"})


# PUBLIC_INTERFACE
class NoteListCreateView(generics.ListCreateAPIView):
    """
    get:
      List notes (non-paginated) ordered by updated_at desc.

    post:
      Create a new note. Requires a non-empty title.
    """
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

    @swagger_auto_schema(
        operation_id="list_notes",
        operation_summary="List notes",
        operation_description="Retrieve a list of notes ordered by last update time.",
        responses={200: NoteSerializer(many=True)},
        tags=["Notes"],
    )
    def get(self, request, *args, **kwargs):
        """
        List all notes.
        """
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="create_note",
        operation_summary="Create note",
        operation_description="Create a new note with a non-empty title. Content is optional.",
        request_body=NoteSerializer,
        responses={
            201: NoteSerializer,
            400: "Validation error"
        },
        tags=["Notes"],
    )
    def post(self, request, *args, **kwargs):
        """
        Create a note.
        """
        return super().post(request, *args, **kwargs)


# PUBLIC_INTERFACE
class NoteRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    get:
      Retrieve a single note by id.

    put:
      Replace note (title required). Returns the updated note.

    patch:
      Partially update a note.

    delete:
      Delete a note by id. Returns 204 on success.
    """
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    lookup_url_kwarg = "id"
    lookup_field = "id"

    @swagger_auto_schema(
        operation_id="retrieve_note",
        operation_summary="Retrieve note",
        operation_description="Retrieve one note by its id.",
        responses={200: NoteSerializer, 404: "Not found"},
        tags=["Notes"],
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="update_note",
        operation_summary="Update note",
        operation_description="Update an existing note (PUT) by id. Title is required.",
        request_body=NoteSerializer,
        responses={200: NoteSerializer, 400: "Validation error", 404: "Not found"},
        tags=["Notes"],
    )
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="partial_update_note",
        operation_summary="Partially update note",
        operation_description="Partially update an existing note (PATCH) by id.",
        request_body=NoteSerializer(partial=True),
        responses={200: NoteSerializer, 400: "Validation error", 404: "Not found"},
        tags=["Notes"],
    )
    def patch(self, request, *args, **kwargs):
        return super().patch(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_id="delete_note",
        operation_summary="Delete note",
        operation_description="Delete note by id.",
        responses={204: "No content", 404: "Not found"},
        tags=["Notes"],
    )
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
