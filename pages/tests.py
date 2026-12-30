from django.test import TestCase
from django.urls import reverse


class PagesTests(TestCase):
    def test_home_status_200(self):
        response = self.client.get(reverse("pages:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome to our Django class site.")

    def test_about_status_200(self):
        response = self.client.get(reverse("pages:about"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Django Foundations")

    def test_signup_page_loads(self):
        response = self.client.get(reverse("signup"))
        self.assertEqual(response.status_code, 200)
