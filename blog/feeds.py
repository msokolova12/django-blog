from django.contrib.syndication.views import Feed
from blog.models import Post


class PostFeed(Feed):
    title = "Maria's blog"
    link = "/"
    description = "Notes on data, pipelines and Django"

    def items(self):
        return [p for p in Post.objects.select_related()
                if p.is_public][:20]

    def item_title(self, item):
        return item.title

    def item_link(self, item):
        return item.get_absolute_url()

    def item_description(self, item):
        return item.body[:200]


feed = PostFeed()
