from django.shortcuts import render, get_object_or_404

from blog.models import Post


def home(request):
    context = {
        "posts": Post.objects.all()
    }
    return render(request, "blog/home.html", context)

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    context = {
        "post": post
    }
    return render(request, "blog/post_detail.html", context)