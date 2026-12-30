from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import DetailView

from .forms import PostForm
from .models import Post


def post_list(request):
    qs = (
        Post.objects.select_related("author")
        .prefetch_related("tags")
        .filter(is_published=True)
    )
    page_obj = Paginator(qs, 10).get_page(request.GET.get("page"))
    return render(
        request,
        "posts/post_list.html",
        {"page_title": "Posts", "page_obj": page_obj, "posts": page_obj.object_list},
    )


class PostDetailView(DetailView):
    """Class-based view demonstrating DetailView with draft visibility control."""

    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        qs = Post.objects.select_related("author").prefetch_related("tags")
        if self.request.user.is_authenticated:
            return qs.filter(Q(is_published=True) | Q(author=self.request.user))
        return qs.filter(is_published=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = self.object.title
        return context


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            return redirect("posts:detail", pk=post.pk)
    else:
        form = PostForm()
    return render(
        request,
        "posts/post_form.html",
        {"page_title": "New Post", "form": form, "heading": "Create Post"},
    )


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("posts:detail", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(
        request,
        "posts/post_form.html",
        {"page_title": f"Edit {post.title}", "form": form, "heading": "Edit Post"},
    )


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        post.delete()
        return redirect("posts:list")
    return render(
        request,
        "posts/post_confirm_delete.html",
        {"page_title": f"Delete {post.title}", "post": post},
    )
