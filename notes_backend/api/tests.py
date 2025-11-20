from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status


class HealthTests(APITestCase):
    def test_health(self):
        url = reverse('Health')  # Make sure the URL is named
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, {"message": "Server is up!"})


class NoteApiTests(APITestCase):
    def test_crud_flow(self):
        # Create
        create_url = reverse('notes-list-create')
        payload = {"title": "First", "content": "Body"}
        r = self.client.post(create_url, payload, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        note_id = r.data["id"]

        # List
        r = self.client.get(create_url)
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertTrue(any(n["id"] == note_id for n in r.data))

        # Retrieve
        detail_url = reverse('notes-detail', kwargs={"id": note_id})
        r = self.client.get(detail_url)
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data["title"], "First")

        # Update (PUT)
        r = self.client.put(detail_url, {"title": "First Updated", "content": "New", "is_archived": False}, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data["title"], "First Updated")

        # Partial update (PATCH)
        r = self.client.patch(detail_url, {"is_archived": True}, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertTrue(r.data["is_archived"])

        # Delete
        r = self.client.delete(detail_url)
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)
