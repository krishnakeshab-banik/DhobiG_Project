from rest_framework.test import APITestCase
from django.urls import reverse


class UserAPITest(APITestCase):

    def setUp(self):
        self.create_url = reverse("create-user")
        self.roommates_url = reverse("view-roommates")

        import uuid

        self.user_data = {
            "name": "Harshit",
            "phone": "1234567890",
            "room_id": "101",
            "email": f"{uuid.uuid4()}@test.com",
            "bed_number": "B1"
        }

    def test_create_user_success(self):
        response = self.client.post(self.create_url, self.user_data, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.data["success"])


    def test_create_user_missing_fields(self):
        response = self.client.post(self.create_url, {
            "name": "Harshit"
        }, format='json')

        self.assertEqual(response.status_code, 400)


    def test_get_profile(self):
        create_response = self.client.post(self.create_url, self.user_data, format='json')

        print(create_response.data)  # DEBUG once

        user_id = create_response.data["data"]["user_id"]

        url = reverse("view-profile", kwargs={"user_id": user_id})
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)


    def test_get_profile_invalid_user(self):
        url = reverse("view-profile", kwargs={"user_id": "9999"})
        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)


    def test_get_roommates(self):
        self.client.post(self.create_url, self.user_data, format='json')
        self.client.post(self.create_url, {
            "name": "Aman",
            "phone": "9999999999",
            "room_id": "101"
        }, format='json')

        response = self.client.get(f"{self.roommates_url}?room_id=101")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["success"])


    def test_roommates_missing_room_id(self):
        response = self.client.get(self.roommates_url)

        self.assertEqual(response.status_code, 400)