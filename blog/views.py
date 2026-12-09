from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Post


def published_posts():
    return Post.objects.filter(
        status=Post.Status.PUBLISHED, publish__lte=timezone.now()
    ).select_related("author")


def home(request):
    posts = published_posts().order_by("-publish", "-pk")
    return render(request, "blog/index.html", {"posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(published_posts(), pk=pk)
    return render(request, "blog/post_detail.html", {"post": post})
