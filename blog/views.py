from datetime import datetime, timedelta

from django.shortcuts import render_to_response, get_object_or_404
from django.template import RequestContext
from django.http import Http404

from blog.models import Post, Tag


def _public(posts):
    return [p for p in posts if p.is_public]


def post_list(request):
    posts = _public(Post.objects.select_related())[:15]
    tags = Tag.objects.filter(posts__isnull=False).distinct()
    return render_to_response(
        "blog/list.html",
        {"posts": posts, "tags": tags},
        context_instance=RequestContext(request))


def post(request, slug):
    p = get_object_or_404(Post, slug=slug)
    if not p.is_public:
        raise Http404()
    return render_to_response(
        "blog/post.html",
        {"post": p, "tags": p.tags.all()},
        context_instance=RequestContext(request))


def post_archive(request):
    year = request.GET.get("year")
    posts = _public(Post.objects.select_related())
    if year:
        posts = [p for p in posts
                 if p.created.year == int(year)]
    by_month = {}
    for p in posts:
        key = p.created.strftime("%Y-%m")
        by_month.setdefault(key, []).append(p)
    return render_to_response(
        "blog/archive.html",
        {"months": sorted(by_month.items(), reverse=True),
         "selected": year},
        context_instance=RequestContext(request))
