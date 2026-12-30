from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post, Tag

User = get_user_model()


class PostTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(username="alice", password="password123")
        self.user_b = User.objects.create_user(username="bob", password="password123")
        self.tag = Tag.objects.create(name="django")
        self.pub_post = Post.objects.create(
            title="Published Post",
            body="Visible to everyone.",
            author=self.user_a,
            is_published=True,
        )
        self.pub_post.tags.add(self.tag)
        self.draft_post = Post.objects.create(
            title="Secret Draft",
            body="Only visible to author.",
            author=self.user_a,
            is_published=False,
        )

    def test_str_representation(self):
        self.assertEqual(str(self.pub_post), "Published Post")
        self.assertEqual(str(self.tag), "django")

    def test_post_list_shows_only_published(self):
        res = self.client.get(reverse("posts:list"))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Published Post")
        self.assertNotContains(res, "Secret Draft")

    def test_post_list_pagination(self):
        for i in range(12):
            Post.objects.create(
                title=f"Extra {i}",
                body="Body",
                author=self.user_a,
                is_published=True,
            )
        res = self.client.get(reverse("posts:list"), {"page": 2})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.context["page_obj"].number, 2)
        self.assertEqual(len(res.context["posts"]), 3)

    def test_post_list_avoids_n_plus_one(self):
        for i in range(5):
            post = Post.objects.create(
                title=f"Perf {i}",
                body="Body",
                author=self.user_a,
                is_published=True,
            )
            post.tags.add(self.tag)
        # Constant queries: COUNT + SELECT posts (JOIN author) + PREFETCH tags
        with self.assertNumQueries(3):
            res = self.client.get(reverse("posts:list"))
            self.assertEqual(res.status_code, 200)

    def test_detail_view_draft_visibility(self):
        # Anonymous gets 404 for draft
        res = self.client.get(reverse("posts:detail", args=[self.draft_post.pk]))
        self.assertEqual(res.status_code, 404)
        # Other user gets 404 for draft
        self.client.force_login(self.user_b)
        res = self.client.get(reverse("posts:detail", args=[self.draft_post.pk]))
        self.assertEqual(res.status_code, 404)
        # Author sees draft
        self.client.force_login(self.user_a)
        res = self.client.get(reverse("posts:detail", args=[self.draft_post.pk]))
        self.assertEqual(res.status_code, 200)

    def test_create_requires_login_and_sets_server_author(self):
        res = self.client.get(reverse("posts:create"))
        self.assertEqual(res.status_code, 302)

        self.client.force_login(self.user_a)
        res = self.client.post(
            reverse("posts:create"),
            {"title": "Created", "body": "New body", "is_published": True},
        )
        self.assertEqual(res.status_code, 302)
        created = Post.objects.get(title="Created")
        self.assertEqual(created.author, self.user_a)

    def test_ownership_blocks_other_user_edit_and_delete(self):
        self.client.force_login(self.user_b)
        edit_res = self.client.post(
            reverse("posts:edit", args=[self.pub_post.pk]),
            {"title": "Hacked", "body": "Nope", "is_published": True},
        )
        del_res = self.client.post(reverse("posts:delete", args=[self.pub_post.pk]))
        self.assertEqual(edit_res.status_code, 404)
        self.assertEqual(del_res.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=self.pub_post.pk).exists())

    def test_owner_can_edit_and_delete(self):
        self.client.force_login(self.user_a)
        edit_res = self.client.post(
            reverse("posts:edit", args=[self.pub_post.pk]),
            {"title": "Updated", "body": "Updated body", "is_published": True},
        )
        self.assertEqual(edit_res.status_code, 302)
        self.pub_post.refresh_from_db()
        self.assertEqual(self.pub_post.title, "Updated")

        del_res = self.client.post(reverse("posts:delete", args=[self.pub_post.pk]))
        self.assertEqual(del_res.status_code, 302)
        self.assertFalse(Post.objects.filter(pk=self.pub_post.pk).exists())

    def test_api_list_and_create_and_ownership(self):
        res = self.client.get("/api/posts/")
        self.assertEqual(res.status_code, 200)
        titles = [item["title"] for item in res.json()["results"]]
        self.assertIn("Published Post", titles)
        self.assertNotIn("Secret Draft", titles)

        # Unauthenticated create rejected
        res = self.client.post("/api/posts/", {"title": "Anon", "body": "No"})
        self.assertEqual(res.status_code, 403)

        # Authenticated create sets author=user_a
        self.client.force_login(self.user_a)
        res = self.client.post(
            "/api/posts/",
            {"title": "API Post", "body": "From DRF", "is_published": True},
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 201)
        api_id = res.json()["id"]
        self.assertEqual(Post.objects.get(pk=api_id).author, self.user_a)

        # User B cannot delete User A's post via API
        self.client.force_login(self.user_b)
        res = self.client.delete(f"/api/posts/{api_id}/")
        self.assertEqual(res.status_code, 403)
